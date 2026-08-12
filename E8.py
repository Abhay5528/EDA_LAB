import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the E6 data
df = pd.read_csv("MOSFET_ID_VDS.csv")

# Convert columns to numeric
df["V_GS (V)"] = pd.to_numeric(df["V_GS (V)"], errors="coerce")
df["V_DS (V)"] = pd.to_numeric(df["V_DS (V)"], errors="coerce")
df["I_D (mA)"] = pd.to_numeric(df["I_D (mA)"], errors="coerce")

# Remove missing values
df = df.dropna()

# Get all VGS values
vgs_values = sorted(df["V_GS (V)"].unique())

print("VGS values:", vgs_values)

# Create second figure for output conductance
plt.figure(figsize=(8, 6))

for vgs in vgs_values:

    # Select data for one VGS
    data = df[df["V_GS (V)"] == vgs].sort_values("V_DS (V)")

    vds = data["V_DS (V)"].to_numpy()
    id_current = data["I_D (mA)"].to_numpy()

    # Numerical gradient: gd = dID/dVDS
    gd = np.gradient(id_current, vds)

    # Plot gd
    plt.plot(
        vds,
        gd,
        marker="o",
        label=f"VGS = {vgs} V"
    )

# Labels
plt.xlabel("VDS (V)")
plt.ylabel("gd (mA/V)")
plt.title("Output Conductance vs VDS")

# Legend and grid
plt.legend()
plt.grid(True)

# Save figure
plt.savefig("E8_gd.png", dpi=300, bbox_inches="tight")

# Show graph
plt.show()

# Calculate ro at highest VGS
highest_vgs = max(vgs_values)

data = df[df["V_GS (V)"] == highest_vgs].sort_values("V_DS (V)")

vds = data["V_DS (V)"].to_numpy()
id_current = data["I_D (mA)"].to_numpy()

gd = np.gradient(id_current, vds)

print("\nHighest VGS =", highest_vgs, "V")

print("\nVDS and gd values:")
for v, g in zip(vds, gd):
    print(f"VDS = {v:.2f} V, gd = {g:.4f} mA/V")

# Take the last point as the saturation-region value
gd_sat = gd[-1]

# Since gd is in mA/V, 1/gd gives kOhm
ro_kohm = 1 / gd_sat

print("\nSaturation-region output conductance:")
print(f"gd = {gd_sat:.4f} mA/V")

print("\nOutput resistance:")
print(f"ro = {ro_kohm:.4f} kOhm")