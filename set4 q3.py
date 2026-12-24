import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Food_Delivery_Orders.csv"
df = pd.read_csv(file_path)

# Calculate travel time
df["Travel_Time_min"] = (
    df["Delivery_Time_min"] - df["Prep_Time_min"]
)

# Set order ID as index
df.set_index("Order_ID", inplace=True)

# Create stacked bar chart
df[["Prep_Time_min", "Travel_Time_min"]].plot(
    kind="bar",
    stacked=True,
    figsize=(9, 5)
)

plt.xlabel("Order ID")
plt.ylabel("Time (minutes)")
plt.title("Preparation Time and Travel Time")
plt.legend(["Preparation Time", "Travel Time"])
plt.tight_layout()
plt.show()

# Display orders with highest travel time
print("Orders sorted by travel time:")
print(df["Travel_Time_min"].sort_values(ascending=False))
