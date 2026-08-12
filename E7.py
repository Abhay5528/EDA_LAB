import pandas as pd
import matplotlib.pyplot as plt

# Load the E6 data
df = pd.read_csv("MOSFET_ID_VDS.csv")

# Convert data columns from text to numbers
df["V_GS (V)"] = pd.to_numeric(df["V_GS (V)"], errors="coerce")
df["V_DS (V)"] = pd.to_numeric(df["V_DS (V)"], errors="coerce")
df["I_D (mA)"] = pd.to_numeric(df["I_D (mA)"], errors="coerce")

# Print column names
print("Columns:")
print(df.columns)

# Print available VGS values
print("\nVGS values:")
print(df["V_GS (V)"].unique())

# Select four gate voltages
vgs_values = sorted(df["V_GS (V)"].dropna().unique())[:4]

# Create figure
plt.figure(figsize=(8, 6))

# Plot ID-VDS curves
for vgs in vgs_values:
    data = df[df["V_GS (V)"] == vgs]

    plt.plot(
        data["V_DS (V)"],
        data["I_D (mA)"],
        marker="o",
        label=f"VGS = {vgs} V"
    )

# Labels
plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.title("MOSFET ID-VDS Characteristics")

# Legend and grid
plt.legend()
plt.grid(True)

# Save PNG at 300 DPI
plt.savefig("E7_ID_VDS.png", dpi=300, bbox_inches="tight")

# Display graph
plt.show()