import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\UPI_Transactions_Quarterly.csv"

df = pd.read_csv(file_path)

df["Period"] = df["Year"].astype(str) + "-" + df["Quarter"]

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Linear scale
axes[0].plot(df["Period"], df["Txn_Volume_Mn"], marker="o")
axes[0].set_title("Linear Scale")
axes[0].set_xlabel("Quarter")
axes[0].set_ylabel("Transaction Volume")
axes[0].tick_params(axis="x", rotation=45)
axes[0].grid(True)

# Logarithmic scale
axes[1].plot(df["Period"], df["Txn_Volume_Mn"], marker="o", color="red")
axes[1].set_yscale("log")
axes[1].set_title("Logarithmic Scale")
axes[1].set_xlabel("Quarter")
axes[1].set_ylabel("Transaction Volume")
axes[1].tick_params(axis="x", rotation=45)
axes[1].grid(True)

plt.suptitle("UPI Transaction Volume Analysis")
plt.tight_layout()
plt.show()

# Calculate growth percentage
df["Growth_Percent"] = df["Txn_Volume_Mn"].pct_change() * 100

print("Quarter-on-Quarter Growth:")
print(df[["Period", "Growth_Percent"]])
