import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Crop_Yield_Data.csv"

df = pd.read_csv(file_path)

X = sm.add_constant(df["Fertilizer_kg_ha"])
y = df["Yield_t_ha"]

model = sm.OLS(y, X).fit()

print(model.summary())

sns.regplot(
    data=df,
    x="Fertilizer_kg_ha",
    y="Yield_t_ha",
    ci=95,
    scatter_kws={"s": 80},
    line_kws={"color": "red"}
)

plt.title("Fertilizer vs Crop Yield")
plt.xlabel("Fertilizer (kg/ha)")
plt.ylabel("Yield (tonnes/ha)")
plt.show()
