
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\Air_Quality_Index.csv"
df = pd.read_csv(file_path)

# Define AQI category order
order = ['Good', 'Satisfactory', 'Poor',
         'Very Poor', 'Severe']

# Convert into ordered categorical
df['AQI_Category'] = pd.Categorical(
    df['AQI_Category'],
    categories=order,
    ordered=True
)

# Count each category
counts = df['AQI_Category'].value_counts().reindex(order)

# Draw bar chart
plt.figure(figsize=(10, 6))

sns.barplot(
    x=counts.index,
    y=counts.values,
    hue=counts.index,
    palette='Reds',
    legend=False
)

plt.title("AQI Category Readings")
plt.xlabel("AQI Category")
plt.ylabel("Number of Readings")
plt.tight_layout()
plt.show()

print("AQI Category Counts:")
print(counts)

print("\nAQI Severity by Month:")
print(df[['Month', 'AQI_Category']])
