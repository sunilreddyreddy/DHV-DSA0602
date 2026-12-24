import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read CSV file
file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Food_Delivery_Orders.csv"
df = pd.read_csv(file_path)

# Get delivery time
delivery_time = df["Delivery_Time_min"]

# Create three histograms
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

bin_widths = [5, 10, 15]

for ax, width in zip(axes, bin_widths):
    bins = np.arange(
        delivery_time.min(),
        delivery_time.max() + width,
        width
    )

    ax.hist(delivery_time, bins=bins, edgecolor="black")
    ax.set_title(f"Bin Width = {width}")
    ax.set_xlabel("Delivery Time (minutes)")
    ax.set_ylabel("Number of Orders")

plt.suptitle("Delivery Time Histograms")
plt.tight_layout()
plt.show()
