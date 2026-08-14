# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt

# df = pd.read_csv("DIODE_IV_Temperature.csv")
# print(df.columns)
# print(df.shape)
# print(df.head())
# # Temperatures required in the experiment
# temperatures = [0, 25, 50, 75]

# # Convert Celsius to Kelvin
# temperatures_K = [T + 273.15 for T in temperatures]

# print("\nTemperatures:")
# for C, K in zip(temperatures, temperatures_K):
#     print(f"{C} °C = {K} K")

# # Create the plot
# plt.figure(figsize=(8, 6))

# # Plot I-V curve for each temperature
# for T_C in temperatures:

#     data_T = df[df["Temperature_C"] == T_C]

#     plt.plot(
#         data_T["Voltage"],
#         data_T["Current"],
#         marker="o",
#         label=f"{T_C} °C"
#     )

# # Axis labels
# plt.xlabel("Diode Voltage, $V_D$ (V)")
# plt.ylabel("Diode Current, $I_D$ (A)")

# # Title
# plt.title("Diode I-V Characteristics at Different Ambient Temperatures")

# # Legend
# plt.legend(title="Temperature")

# # Grid
# plt.grid(True)

# # Make layout neat
# plt.tight_layout()

# # Save as PNG at 350 dpi
# plt.savefig(
#     "E11_diode_IV_characteristics.png",
#     dpi=350,
#     bbox_inches="tight"
# )

# # Show the graph
# plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------------
# E11: Diode Characteristics
# -----------------------------------------

# Load CSV file
df = pd.read_csv("Diode_IV_Temperature.csv")

# Remove any unwanted spaces from column names
df.columns = df.columns.str.strip()

# Display column names and first few rows
print("Column names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

# Required temperatures in Celsius
temperatures_C = [0, 25, 50, 75]

# Convert Celsius to Kelvin
temperatures_K = [T + 273.15 for T in temperatures_C]

print("\nTemperatures:")
for C, K in zip(temperatures_C, temperatures_K):
    print(f"{C} °C = {K:.2f} K")

# -----------------------------------------
# Plot I-V curves
# -----------------------------------------

plt.figure(figsize=(8, 6))

for T in temperatures_C:

    # Select data for this temperature
    data_T = df[df["T (C)"] == T]

    # Plot Voltage vs Current
    plt.plot(
        data_T["V (V)"],
        data_T["I (mA)"],
        label=f"{T} °C"
    )

# -----------------------------------------
# Graph formatting
# -----------------------------------------

plt.xlabel("Diode Voltage, $V_D$ (V)")
plt.ylabel("Diode Current, $I_D$ (mA)")

plt.title("Diode I-V Characteristics at Different Ambient Temperatures")

plt.legend(title="Temperature")

plt.grid(True)

plt.tight_layout()

# Save PNG at 350 dpi
plt.savefig(
    "E11_Diode_IV_Temperature.png",
    dpi=350,
    bbox_inches="tight"
)

# Display graph
plt.show()