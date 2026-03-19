# ⚛️ Quantum Chemistry with VQE & Machine Learning

> Simulating molecular energies using Variational Quantum Eigensolver (VQE) and enhancing predictions with machine learning.

---

## 📖 Overview

This project explores quantum computing techniques for solving molecular electronic structure problems, focusing on Hydrogen (H₂) and Lithium Hydride (LiH).

It combines:

* **Quantum simulation (VQE)**
* **Classical computational chemistry (Hartree–Fock)**
* **Machine learning (regression models)**

The goal is to model **potential energy surfaces (PES)** and compare quantum and classical approaches.

---

## ✨ Features

* ⚛️ Quantum circuit simulation (entanglement & measurement)
* 🔬 VQE implementation using UCCSD ansatz
* 🧪 Hartree–Fock baseline comparison
* 📈 Potential energy surface generation
* 🤖 Machine learning regression on quantum data
* 📊 Clear visualisation of energy curves

---

## 🛠️ Tech Stack

**Quantum Computing**

* Qiskit
* Qiskit Nature
* Qiskit Algorithms

**Scientific Computing**

* NumPy
* Pandas

**Machine Learning**

* Scikit-learn

**Visualisation**

* Matplotlib

---

## 📂 Project Structure

```
.
├── H2.py                      # Bell state quantum circuit
├── LiH.py                     # Single LiH VQE calculation
├── LiH_surface_plot.py        # Generates PES data
├── vqe_surface_plot_ML.py     # ML model on VQE results
├── lih_surface_plot_data.csv  # Generated data
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install qiskit qiskit-nature qiskit-aer matplotlib numpy pandas scikit-learn
```

---

## ▶️ Usage

### Run Bell state simulation

```bash
python H2.py
```

### Run LiH VQE calculation

```bash
python LiH.py
```

### Generate LiH potential energy surface

```bash
python LiH_surface_plot.py
```

### Run ML model on VQE data

```bash
python vqe_surface_plot_ML.py
```

---

## 🧠 How It Works

### Quantum Chemistry Pipeline

1. Define molecular geometry (LiH)
2. Compute electronic structure (PySCF)
3. Apply Freeze Core approximation
4. Map Hamiltonian to qubits (Jordan–Wigner)
5. Run VQE:

   * Ansatz: UCCSD
   * Optimiser: COBYLA
6. Compute ground state energy

---

### Machine Learning Integration

* Polynomial regression (degree 4) is trained on VQE energy outputs
* Model predicts a smooth potential energy curve
* Compared against VQE and Hartree–Fock results

---

## 📊 Results

* VQE improves upon Hartree–Fock by capturing electron correlation
* Energy curves behave physically across bond distances
* ML model successfully approximates VQE outputs

---

## 🚧 Challenges & Learnings

* Mapping quantum chemistry problems to qubits
* Optimisation challenges in VQE
* Computational cost of simulations
* Combining quantum outputs with ML models

---

## 🔮 Future Improvements

* Use advanced ansätze (e.g. ADAPT-VQE)
* Try alternative optimisers (SPSA, gradient-based)
* Replace regression with neural networks
* Run on real quantum hardware
* Extend to larger molecules

---

## 👤 Author

* Wasil
* GitHub: https://github.com/wasil202

---

## ⭐ Acknowledgements

* Qiskit documentation
* Quantum chemistry research literature
