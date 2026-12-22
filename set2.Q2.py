
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Air_Quality_Index.csv"
df = pd.read_csv(file_path)

# Select pollutant columns
data = df.set_index('Station')[['PM2_5', 'PM10', 'NO2']]

# Create heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(data, annot=True, cmap='viridis',
            fmt='.0f')

plt.title("Air Quality Pollutant Heatmap")
plt.xlabel("Pollutants")
plt.ylabel("Stations")
plt.tight_layout()
plt.show()
