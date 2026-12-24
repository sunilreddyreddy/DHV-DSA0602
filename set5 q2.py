import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Ride_Hailing_Trips.csv"
df = pd.read_csv(file_path)

# Create two side-by-side plots
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Linear scale plot
axes[0].scatter(
    df["Distance_km"],
    df["Fare_Rs"],
    color="blue"
)

axes[0].set_title("Linear Scale")
axes[0].set_xlabel("Distance (KM)")
axes[0].set_ylabel("Fare (Rs)")
axes[0].grid(True)

# Logarithmic scale plot
axes[1].scatter(
    df["Distance_km"],
    df["Fare_Rs"],
    color="red"
)

axes[1].set_xscale("log")
axes[1].set_yscale("log")

axes[1].set_title("Logarithmic Scale")
axes[1].set_xlabel("Distance (KM)")
axes[1].set_ylabel("Fare (Rs)")
axes[1].grid(True)

plt.suptitle("Distance vs Fare")
plt.tight_layout()
plt.show()
