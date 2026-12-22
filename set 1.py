import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Samsung\OneDrive\DHV LAB EXPERIMENTSS\EV_Charging_Sessions (1).csv")

hours = df["Start_Hour"]
energy = df["Energy_kWh"]

theta = np.linspace(0, 2*np.pi, len(hours), endpoint=False)
width = 2*np.pi / len(hours)

fig, ax = plt.subplots(subplot_kw={"projection": "polar"})
ax.bar(theta, energy, width=width)
ax.set_xticks(theta)
ax.set_xticklabels(hours)
ax.set_title("Radial Bar Chart")
plt.show()

plt.bar(hours, energy)
plt.xlabel("Start Hour")
plt.ylabel("Energy (kWh)")
plt.title("Cartesian Bar Chart")
plt.show()
