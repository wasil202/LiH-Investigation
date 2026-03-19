import matplotlib.pyplot as plt
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.transformers import FreezeCoreTransformer
from qiskit_nature.second_q.mappers import JordanWignerMapper
from qiskit_nature.second_q.circuit.library import HartreeFock, UCCSD
from qiskit_algorithms.minimum_eigensolvers import VQE
from qiskit_algorithms.optimizers import COBYLA
from qiskit.primitives import StatevectorEstimator
import numpy as np 
import csv


'''
We consider only outer Li electron, assume inner electrons are frozen
Below we create the LiH geoemtry
'''

R_values = np.linspace(1.0, 3.0, 100)  # 10 bond distances
energies = []
hf_energies = []

for R in R_values:

    atom = f"Li 0.0 0.0 0.0; H 0.0 0.0 {R}" # putting lithium at (0,0,0) and H at (0,0,R), f string
    # Build a LiH module

    driver = PySCFDriver(atom=atom, basis="sto3g")  #calculating the electronic structure of this atom
    # we use the basis to approximate the wavefunction, STO-3G is a minimal basis set.

    problem = driver.run() # hartree fock approximation

    hf_energy = problem.reference_energy + problem.nuclear_repulsion_energy # not removed anything yet so full energy
    hf_energies.append(hf_energy) 


    # builds the moelcular orbitals and calculates the molecular integrals to build the electronic hamiltonian
    # problem is an object which contains all this data.

    print("-------------------------------------------")
    print(f"\nRunning LiH simulation for R = {R:.2f} Å")
    print("     ")
    '''
    Above steps essentially just gives us the Hamiltonian of the electronic system we specified. It is hidden inside problem
    '''

    # print("Num particles:", problem.num_particles)
    # print("Num spatial orbitals:", problem.num_spatial_orbitals)
    # print("----------------------------")

    transformer = FreezeCoreTransformer() # creates an object to modify the problems electronic structure.
    problem_fc = transformer.transform(problem) # applying the freeze core rule to the original problem we defined above.

    '''
    We have no simplified the full Hamiltonian and removed the inactive electron core part. 
    These electrons are bound tightly and not important for bonding.
    '''

    num_particles = problem_fc.num_particles
    num_spatial_orbitals = problem_fc.num_spatial_orbitals
    # before freexing inner electrons we had (2,2) which was 4 active electrons, note brackets mean spin up and spin down
    # print("Num particles:", num_particles) # output is (,) where (1,1) means system has 2 active electrons in system, both outer shell ones. 
    # print("Num spatial orbitals:", num_spatial_orbitals)
    # print("----------------------------")

    # extracting the hamiltonian
    second_q_operators = problem_fc.second_q_ops() # pulls out second quantised operators
    hamiltonian = second_q_operators[0] # extracts second quantised hamiltonian in terms of creating and annihilation operators
    # has form as sum of the creation and annihilaton operators with the coefficients.

    # print("Number of terms in hamiltonian:", len(hamiltonian))

    '''
    - In H2 we used the Jordan-Wiger transfromation to map spin orbitals to fermions
    - Now we want to map the second quantisation hamiltonian into a hamiltonian in terms of the Pauli matricies so computer
    can interpret it
    '''

    mapper = JordanWignerMapper() # 1 spin orbital per qubit
    mapped_hamiltonian = mapper.map(hamiltonian) # mapping the hamiltonian to a version made of pauli matricies
    # print("\nNumber of qubits required by the simulation:", mapped_hamiltonian.num_qubits)
    # print("Number of Pauli terms in mapped Hamiltonian:", len(mapped_hamiltonian))

    '''
    Now we create an initial state, this will be the hartree fock state
    '''

    initial_state = HartreeFock(
        num_spatial_orbitals=num_spatial_orbitals,
        num_particles=num_particles,
        qubit_mapper=mapper
    )

    '''
    Jordan-Wigner maps so we have a level for spin up and spin down, the spin up orbitals are collected first then spin down
    So if we have 10 orbitals in total the first 5 (alpha) will be spin up and second 5 spin down (beta)
    Pauli Exclusion Principle then used and we get our ground state
    '''

    # print(initial_state.draw())
    # This circuit takes |0000000000> and applies bit flip gates to turn it to |1000010000⟩

    '''
    Creating the Ansatz circuit, this is the circuit we use to iterate, we use a UCCSD anstaz
    '''

    # Create the UCCSD ansatz, this is chemically motivated
    ansatz = UCCSD(
        num_spatial_orbitals=num_spatial_orbitals,
        num_particles=num_particles,
        qubit_mapper=mapper,
        initial_state=initial_state # apply the anstaz to the initial state
    )

    # print(ansatz.draw()) # anstaz circuit 
    # print(ansatz.decompose().decompose().draw()) # to see the full gate sequence, it's long 
    # print("\nNumber of parameters:", ansatz.num_parameters) # number of parameters

    '''
    After the anstaz circuit is run for each iteration we create a new wavefunction and then are ready to measure 
    the energy as the expectaton value of the hamiltonian using this new wf.
    '''

    optimizer = COBYLA(maxiter=200) # defines a classical optimisation algorithm.

    '''
    COBYLA is a derviative free optimsation method which is good as it's hard to find gradients of the energy function as
    it's an expectation value
    each iteration will have it's own set of parameters and value for the final calcualte energy
    we will stop when we reach convergence or we have tried 200 iterations. 
    '''

    estimator = StatevectorEstimator() # this will run the circuit and compute the parametise wave function on quantum simulator
    vqe = VQE(estimator, ansatz, optimizer) # VQE Object
    result = vqe.compute_minimum_eigenvalue(mapped_hamiltonian) #running VQE with the defined anstaz and the qubit hamiltonian we had

    # so we are solving the energy eigenvalue equation, the ground state energy is lowest eigenvalue, we want to compute this
    # result will store the final value and the optimal parameters
    # final evalue is stored as a complex number so must use .real

    electronic_energy = result.eigenvalue.real
    
    
    # 1 Hartree is 27.2eV (gs energy of hydrogen)
    # this is only electronic energy, no nuclear repulsion

    # We need to add the nuclear repulsion, it depends on the geometry of the system
    nuclear_energy = problem_fc.nuclear_repulsion_energy
    frozen_core_energy_shift = problem_fc.reference_energy

    total_energy = electronic_energy + nuclear_energy + frozen_core_energy_shift
    

    energies.append(total_energy) # adding value to empty array for plotting later
    print("Ground state energy in Hartrees:", total_energy)

with open("lih_surface_plot_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Bond_Distance_Angstrom", "VQE_Energy_Hartree", "HF_Energy_Hartree"])

    for R, E_vqe, E_hf in zip(R_values, energies, hf_energies):
        writer.writerow([R, E_vqe, E_hf])

print("\nResults saved to csv file")

plt.figure(figsize=(6,4))

plt.plot(R_values, energies, marker="o", label="VQE")
plt.plot(R_values, hf_energies, marker="x", linestyle="--", label="Hartree-Fock")

plt.xlabel("Li–H Bond Distance (Å)")
plt.ylabel("Energy (Hartree)")
plt.title("LiH Potential Energy Surface")
plt.legend()
plt.grid()

plt.show()
# at end also plot the ridge regression model graph also