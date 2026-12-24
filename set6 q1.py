import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\UPI_Transactions_Quarterly.csv"

df = pd.read_csv(file_path)

# Convert quarter into month
df["Month"] = df["Quarter"].str.extract(r"Q(\d)").astype(int) * 3 - 2

# Create date column
df["Date"] = pd.to_datetime(
    df["Year"].astype(str) + "-" +
    df["Month"].astype(str) + "-01"
)

# Sort data
df = df.sort_values("Date")
df.set_index("Date", inplace=True)

# Select transaction volume
ts = df["Txn_Volume_Mn"]

# Time series decomposition
result = seasonal_decompose(
    ts,
    model="additive",
    period=4
)

# Display graph
result.plot()
plt.suptitle("UPI Transaction Volume Decomposition")
plt.tight_layout()
plt.show()

# Display results
print("Trend:")
print(result.trend)

print("Seasonal:")
print(result.seasonal)

print("Residual:")
print(result.resid)
