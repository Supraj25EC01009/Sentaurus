import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load 0.4 VDS data
data = pd.read_csv("idvg_0.4_0.3nm.csv")

# First column = VGS, second column = ID
VGS = data.iloc[:, 0]
ID = data.iloc[:, 1]

# Remove invalid current values
mask = ID > 0
VGS = VGS[mask]
ID = ID[mask]

# -------------------------------
# 1. Linear ID-VGS graph
# -------------------------------
plt.figure()
plt.plot(VGS, ID)
plt.xlabel("VGS (V)")
plt.ylabel("ID (A)")
plt.title("ID-VGS Characteristic (VDS = 0.4 V)")
plt.grid()
plt.show()

# -------------------------------
# 2. Log ID-VGS graph
# -------------------------------
logID = np.log10(ID)

plt.figure()
plt.plot(VGS, logID)
plt.xlabel("VGS (V)")
plt.ylabel("log10(ID)")
plt.title("Log(ID)-VGS Characteristic (VDS = 0.4 V)")
plt.grid()
plt.show()

# -------------------------------
# 3. VTH by linear extrapolation
# -------------------------------

# Select the approximately linear ON-region.
# Change these limits if needed after seeing your graph.
mask_vth = (VGS >= 1.0) & (VGS <= 2.5)

m, c = np.polyfit(VGS[mask_vth], ID[mask_vth], 1)

VTH = -c / m

print("VTH =", VTH, "V")

# Plot VTH extraction
plt.figure()
plt.plot(VGS, ID, label="Simulation")
plt.plot(
    VGS[mask_vth],
    m * VGS[mask_vth] + c,
    '--',
    label="Linear fit"
)
plt.axvline(VTH, linestyle='--', label=f"VTH = {VTH:.3f} V")
plt.xlabel("VGS (V)")
plt.ylabel("ID (A)")
plt.title("VTH Extraction (VDS = 0.4 V)")
plt.legend()
plt.grid()
plt.show()

# -------------------------------
# 4. Subthreshold Slope
# -------------------------------

# Choose the straight subthreshold region.
# Check your log graph and adjust these limits.
mask_ss = (VGS >= 0.3) & (VGS <= 0.7)

m_ss, c_ss = np.polyfit(VGS[mask_ss], logID[mask_ss], 1)

SS = 1000 / m_ss

print("Subthreshold Slope =", SS, "mV/decade")