import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

dft = pd.read_csv("MOSFET_ID_VDS.csv")

# Remove extra spaces from column names
dft.columns = dft.columns.str.strip()

# Select VDS = 5 V transfer characteristic
data = dft[dft["V_DS (V)"] == 5.0]

# Extract VGS and ID
VGS = data["V_GS (V)"]
ID = data["I_D (mA)"]

# Convert mA to A
ID_A = ID * 1e-3

# Calculate sqrt(ID)
sqrt_ID = np.sqrt(ID_A)

# Linear fitting region
fit = VGS >= 3.0

# Linear fit
m, c = np.polyfit(VGS[fit], sqrt_ID[fit], 1)

# Threshold voltage
VT = -c / m

print("Slope =", m)
print("Intercept =", c)
print("Threshold Voltage VT =", VT, "V")

# Generate fitted line
x_fit = np.linspace(VT, VGS.max(), 100)
y_fit = m * x_fit + c

# Plot
plt.figure(figsize=(7, 5))

plt.scatter(VGS, sqrt_ID, label="Data (VDS = 5 V)")
plt.plot(x_fit, y_fit, label="Linear Extrapolation")

plt.axhline(0, linewidth=1)
plt.axvline(VT, linestyle="--",
            label=f"VT = {VT:.3f} V")

plt.xlabel("$V_{GS}$ (V)")
plt.ylabel(r"$\sqrt{I_D}$ ($\sqrt{A}$)")
plt.title("Threshold Voltage Extraction")
plt.grid(True)
plt.legend()

plt.show()