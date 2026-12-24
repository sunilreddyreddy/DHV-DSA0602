import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\UPI_Transactions_Quarterly.csv"

df = pd.read_csv(file_path)

df["Period"] = df["Year"].astype(str) + "-" + df["Quarter"]

p2p = df["P2P_Share_pct"]
p2m = df["P2M_Share_pct"]

plt.figure(figsize=(10, 5))

plt.stackplot(
    df["Period"],
    p2p,
    p2m,
    labels=["P2P Payments", "P2M Payments"],
    alpha=0.8
)

plt.xlabel("Quarter")
plt.ylabel("Payment Share (%)")
plt.title("UPI P2P and P2M Payment Share")
plt.legend(loc="upper left")
plt.xticks(rotation=45)
plt.ylim(0, 100)

plt.tight_layout()
plt.show()

print("P2P Share:")
print(p2p)

print("P2M Share:")
print(p2m)
