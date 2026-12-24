import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Ride_Hailing_Trips.csv"
df = pd.read_csv(file_path)

# Calculate fare per km
df["Fare_Per_Km"] = df["Fare_Rs"] / df["Distance_km"]

# Calculate average fare per vehicle type
avg_fare = df.groupby("Vehicle_Type")["Fare_Per_Km"].mean()

# Sort from highest to lowest
avg_fare = avg_fare.sort_values(ascending=False)

# Create lollipop chart
plt.figure(figsize=(8, 5))

plt.hlines(
    y=avg_fare.index,
    xmin=0,
    xmax=avg_fare.values,
    color="blue"
)

plt.plot(avg_fare.values, avg_fare.index, "o", color="red")

plt.xlabel("Average Fare per KM (Rs)")
plt.ylabel("Vehicle Type")
plt.title("Average Fare per KM by Vehicle Type")
plt.grid(axis="x")
plt.show()

print("Average Fare per KM:")
print(avg_fare)
