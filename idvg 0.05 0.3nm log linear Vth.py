import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read 0.05 V data
data = pd.read_csv("idvg_0.05_0.3nm.csv")

VGS = data.iloc[:, 0].values
ID = data.iloc[:, 1].values

# Remove zero/negative ID values for log calculation
valid = ID > 0
VGS_log = VGS[valid]
ID_log = ID[valid]

# ------------------------------------------------
# 1. Linear ID-VGS plot
# ------------------------------------------------
plt.figure()
plt.plot(VGS, ID)
plt.xlabel("VGS (V)")
plt.ylabel("ID (A)")
plt.title("ID-VGS at VDS = 0.05 V")
plt.grid(True)
plt.show()

# ------------------------------------------------
# 2. Logarithmic ID-VGS plot
# ------------------------------------------------
plt.figure()
plt.semilogy(VGS_log, ID_log)
plt.xlabel("VGS (V)")
plt.ylabel("ID (A)")
plt.title("Log ID-VGS at VDS = 0.05 V")
plt.grid(True)
plt.show()

# ------------------------------------------------
# 3. VTH by linear extrapolation
# ------------------------------------------------
# Linear region used for extrapolation
vth_region = (VGS >= 1.0) & (VGS <= 2.5)

m, c = np.polyfit(VGS[vth_region], ID[vth_region], 1)

VTH = -c / m

print("VTH =", VTH, "V")

# Plot linear extrapolation
plt.figure()
plt.plot(VGS, ID, label="Simulation")
plt.plot(VGS[vth_region],
         m * VGS[vth_region] + c,
         "--",
         label="Linear extrapolation")
plt.axvline(VTH, linestyle="--", label=f"VTH = {VTH:.4f} V")
plt.xlabel("VGS (V)")
plt.ylabel("ID (A)")
plt.title("VTH Extraction at VDS = 0.05 V")
plt.legend()
plt.grid(True)
plt.show()

# ------------------------------------------------
# 4. Subthreshold slope
# ------------------------------------------------
# Choose the straight subthreshold region
ss_region = (VGS_log >= 0.3) & (VGS_log <= 0.6)

log_ID = np.log10(ID_log)

m_ss, c_ss = np.polyfit(
    VGS_log[ss_region],
    log_ID[ss_region],
    1
)

SS = 1000 / m_ss

print("Subthreshold Slope =", SS, "mV/decade")