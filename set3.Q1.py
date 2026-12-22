import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from statsmodels.nonparametric.smoothers_lowess import lowess

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Crop_Yield_Data.csv"

df = pd.read_csv(file_path)

sns.scatterplot(
    data=df,
    x="Rainfall_mm",
    y="Yield_t_ha",
    hue="Crop",
    style="Irrigation",
    s=100
)

smooth = lowess(df["Yield_t_ha"], df["Rainfall_mm"])

plt.plot(smooth[:, 0], smooth[:, 1], color="red", label="LOWESS")

plt.title("Rainfall vs Crop Yield")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Yield (tonnes/ha)")
plt.legend()
plt.show()
