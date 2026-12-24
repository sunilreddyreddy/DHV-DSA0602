import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read CSV file
file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Food_Delivery_Orders.csv"
df = pd.read_csv(file_path)

# Get required columns
x = df["Distance_km"]
y = df["Delivery_Time_min"]

# Bubble sizes
sizes = df["Order_Value_Rs"] / 2

# Create bubble chart
plt.figure(figsize=(8, 5))

scatter = plt.scatter(
    x, y,
    s=sizes,
    c=df["Rating"],
    cmap="viridis",
    alpha=0.7,
    edgecolors="black"
)

# Add regression line
m, b = np.polyfit(x, y, 1)

x_line = np.linspace(x.min(), x.max(), 100)
y_line = m * x_line + b

plt.plot(x_line, y_line, color="red", label="Regression Line")

# Add colour bar
plt.colorbar(scatter, label="Customer Rating")

plt.xlabel("Distance (km)")
plt.ylabel("Delivery Time (minutes)")
plt.title("Bubble Chart: Distance vs Delivery Time")
plt.legend()
plt.show()

print("Slope:", m)
print("Intercept:", b)
