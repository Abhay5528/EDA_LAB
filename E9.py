import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the ID-VGS sweep data
dft = pd.read_csv("MOSFET_ID_VDS.csv")
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2)) # two panels side by side
# Group the data according to V_DS
for v_ds, group in dft.groupby("V_DS (V)"):

    # Sort the data according to V_GS
    group = group.sort_values("V_GS (V)")

    # Calculate transconductance:
    # gm = dI_D / dV_GS
    gm = np.gradient(
        group["I_D (mA)"],
        group["V_GS (V)"]
    )

    # Plot ID versus VGS
    ax[0].plot(
        group["V_GS (V)"],
        group["I_D (mA)"],
        linewidth=2,
        label=f"$V_{{DS}}$ = {v_ds} V"
    )

    # Plot gm versus VGS
    ax[1].plot(
        group["V_GS (V)"],
        gm,
        linewidth=2,
        label=f"$V_{{DS}}$ = {v_ds} V"
    )

# First plot: Transfer characteristics
ax[0].set_title(
    "Transfer characteristics",
    fontweight="bold"
)

ax[0].set_xlabel("$V_{GS}$ (V)")
ax[0].set_ylabel("$I_D$ (mA)")

# Second plot: Transconductance
ax[1].set_title(
    r"Transconductance $g_m = dI_D/dV_{GS}$",
    fontweight="bold"
)

ax[1].set_xlabel("$V_{GS}$ (V)")
ax[1].set_ylabel("$g_m$ (mS)")

# Add grid and legend to both plots
for a in ax:
    a.grid(True, linestyle="--", alpha=0.6)
    a.legend(fontsize=9)

# Adjust the layout
plt.tight_layout()

# Save the figure at 300 dpi
plt.savefig("gm_transfer.png", dpi=300)

# Display the plots
plt.show()