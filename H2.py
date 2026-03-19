from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

qc = QuantumCircuit(2,2) # circuit with 2 qubits and 2 classical bits to store measurement results
# default initial state is |00> for 2 qubits
# we created 2 quantum states and 2 classical states


# index 0 refers to first qubit in state and 1 refers to second qubit
qc.h(0) # apply hadamard gate to the first qubit of the initial state |00>
qc.cx(0,1) # applies a cnot gate where 0 qubit is the control and 1 qubit is the target
# CNOT then gives an equal superposition of the |00> and |11> states


qc.measure([0,1],[0,1]) # we measure so the qubit state collapses
# first bracket specifies which qubits to measure, here we measure qubits 0 and 1
# second bracket shows where to save the measurement results, in the 0 and 1 classical bits.

sim = AerSimulator() # creating quantum circuit simulator

result = sim.run(qc, shots=10000).result() # run the circuit 10000 times and store results.
counts = result.get_counts() # sees how many times we get each measurement outcome
print(counts)

# Convert counts to percentages

total = sum(counts.values())
states = list(counts.keys())
labels = [f"|{s}⟩" for s in states]
fractions = [counts[s] / total for s in states]

plt.pie(fractions, labels=labels, autopct='%1.1f%%')
plt.show()
# plt.title("Measurement Distribution")
# plt.legend([f"Total shots: {total}"], loc="upper right")
# plt.bar(labels, fractions)

# plt.xlabel("State")
# plt.ylabel("Fraction")
# plt.title("Measurement Distribution")
# plt.show()