import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Ride_Hailing_Trips.csv"
df = pd.read_csv(file_path)

# Sort data by pickup hour
df = df.sort_values("Pickup_Hour")

# Separate surge and normal trips
high_surge = df[df["Surge_Multiplier"] > 1.4]
normal_surge = df[df["Surge_Multiplier"] <= 1.4]

# Create line chart
plt.figure(figsize=(8, 5))

# Plot normal trips in grey
plt.plot(
    normal_surge["Pickup_Hour"],
    normal_surge["Surge_Multiplier"],
    color="grey",
    marker="o",
    label="Surge <= 1.4"
)

# Plot high surge trips in red
plt.plot(
    high_surge["Pickup_Hour"],
    high_surge["Surge_Multiplier"],
    color="red",
    marker="o",
    label="Surge > 1.4"
)

# Find highest surge
max_row = df.loc[df["Surge_Multiplier"].idxmax()]

# Annotate highest surge
plt.annotate(
    "Highest Surge",
    xy=(max_row["Pickup_Hour"], max_row["Surge_Multiplier"]),
    xytext=(max_row["Pickup_Hour"] - 5, max_row["Surge_Multiplier"] + 0.1),
    arrowprops=dict(arrowstyle="->", color="black")
)

plt.xlabel("Pickup Hour")
plt.ylabel("Surge Multiplier")
plt.title("Surge Multiplier by Pickup Hour")
plt.legend()
plt.grid(True)
plt.show()

print("Highest Surge:")
print(max_row)
