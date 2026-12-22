
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Air_Quality_Index.csv"
df = pd.read_csv(file_path)

# Convert wide format into long format
melted = pd.melt(
    df,
    id_vars=['City', 'Station'],
    value_vars=['PM2_5', 'PM10', 'NO2'],
    var_name='Pollutant',
    value_name='Level'
)

# Grouped bar chart
plt.figure(figsize=(12, 6))
sns.barplot(data=melted, x='Station', y='Level',
            hue='Pollutant')

plt.axhline(60, color='red', linestyle='--',
            label='Reference Line (60)')

plt.title("Pollutant Levels by Station")
plt.xlabel("Station")
plt.ylabel("Pollutant Level (µg/m³)")
plt.legend()
plt.tight_layout()
plt.show()

print("Stations exceeding 60:")
print(melted[melted['Level'] > 60])
