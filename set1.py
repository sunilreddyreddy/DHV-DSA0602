import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\EV_Charging_Sessions (1).csv")

sns.violinplot(data=df, x="Charger_Type", y="Duration_min")
sns.stripplot(data=df, x="Charger_Type", y="Duration_min",
              color="red", jitter=True)

plt.title("Charging Duration by Charger Type")
plt.show()

print(df.groupby("Charger_Type")["Duration_min"].agg(
    ["min", "max", "median"]
))
