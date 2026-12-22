import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Crop_Yield_Data.csv"

df = pd.read_csv(file_path)

sns.boxplot(
    data=df,
    x="Irrigation",
    y="Yield_t_ha",
    showmeans=True
)

plt.title("Crop Yield by Irrigation")
plt.xlabel("Irrigation")
plt.ylabel("Yield (tonnes/ha)")
plt.show()

print(df.groupby("Irrigation")["Yield_t_ha"].mean())
