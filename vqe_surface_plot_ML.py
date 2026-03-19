import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

# Load data
df = pd.read_csv("lih_surface_plot_data.csv")

# Clean column names in case of extra spaces/newlines
df.columns = [col.strip() for col in df.columns]

# Extract data
X = df[["Bond_Distance_Angstrom"]].values
y_vqe = df["VQE_Energy_Hartree"].values
y_hf = df["HF_Energy_Hartree"].values

# Simple ML model: polynomial regression
model = make_pipeline(
    PolynomialFeatures(degree=4),
    LinearRegression()
)

# Train model to reproduce VQE energies
model.fit(X, y_vqe)

# Smooth curve for plotting
X_plot = np.linspace(X.min(), X.max(), 300).reshape(-1, 1)
y_ml = model.predict(X_plot)

# Interpolate HF and VQE for smooth plotting
y_vqe_plot = np.interp(X_plot.flatten(), X.flatten(), y_vqe)
y_hf_plot = np.interp(X_plot.flatten(), X.flatten(), y_hf)

# Plot all three lines
plt.figure(figsize=(8, 5))
plt.plot(X_plot, y_vqe_plot, label="VQE", linewidth=2)
plt.plot(X_plot, y_hf_plot, label="Hartree-Fock", linestyle="--", linewidth=2)
plt.plot(X_plot, y_ml, label="VQE ML Prediction", linewidth=2)

# Show original data points
# plt.scatter(X, y_vqe, s=40)
# plt.scatter(X, y_hf, s=40)

plt.xlabel("LiH Bond Distance (Å)")
plt.ylabel("Energy (Hartree)")
plt.title("LiH Potential Energy Surface: HF vs VQE vs ML")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()