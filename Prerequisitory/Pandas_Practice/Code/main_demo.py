"""
Starter script demonstrating NumPy, Pandas, and Matplotlib.
Run this file with your virtual environment Python.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Resolve path to the data folder
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

print(f"Data directory: {DATA_DIR}")

# 2. Reading a CSV file from the 'data' directory using Pandas
csv_path = DATA_DIR / "placement.csv"
if csv_path.exists():
    df = pd.read_csv(csv_path)
    print("\n--- Pandas DataFrame Head ---")
    print(df.head())
    print("\n--- Summary Statistics ---")
    print(df.describe())
else:
    print(f"File not found: {csv_path}")

# 3. Working with NumPy
print("\n--- NumPy Demonstration ---")
data_array = np.random.normal(loc=50, scale=10, size=100)
mean_val = np.mean(data_array)
std_val = np.std(data_array)
print(f"Random Array Mean: {mean_val:.2f}, Std: {std_val:.2f}")

# 4. Matplotlib Plotting
print("\n--- Generating Plot ---")
plt.figure(figsize=(8, 4))
plt.hist(data_array, bins=15, color="skyblue", edgecolor="black")
plt.title("Sample Distribution (NumPy + Matplotlib)")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.grid(True, linestyle="--", alpha=0.6)

# Save figure in the data folder or display it
plot_output = DATA_DIR / "sample_plot.png"
plt.savefig(plot_output)
print(f"Plot saved successfully to: {plot_output}")
# Uncomment to display window interactively:
# plt.show()
