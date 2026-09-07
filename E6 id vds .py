import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read CSV
data = pd.read_csv("E6_data.csv")

# VGS = 0.3 V
VDS_03 = data.iloc[:, 0].dropna().values
ID_03  = data.iloc[:, 1].dropna().values

# VGS = 0.6 V
VDS_06 = data.iloc[:, 2].dropna().values
ID_06  = data.iloc[:, 3].dropna().values

# VGS = 0.9 V
VDS_09 = data.iloc[:, 4].dropna().values
ID_09  = data.iloc[:, 5].dropna().values

# VGS = 1.5 V
VDS_15 = data.iloc[:, 6].dropna().values
ID_15  = data.iloc[:, 7].dropna().values


# --------------------------------
# ONE ID-VDS FAMILY GRAPH
# --------------------------------

plt.figure(figsize=(8,6))

plt.plot(VDS_03, ID_03, label="VGS = 0.3 V")
plt.plot(VDS_06, ID_06, label="VGS = 0.6 V")
plt.plot(VDS_09, ID_09, label="VGS = 0.9 V")
plt.plot(VDS_15, ID_15, label="VGS = 1.5 V")

plt.xlabel("VDS (V)")
plt.ylabel("ID (A)")
plt.title("ID-VDS Characteristics")
plt.grid(True)
plt.legend()
plt.show()


# --------------------------------
# gd = dID/dVDS
# --------------------------------

gd_03 = np.gradient(ID_03, VDS_03)
gd_06 = np.gradient(ID_06, VDS_06)
gd_09 = np.gradient(ID_09, VDS_09)
gd_15 = np.gradient(ID_15, VDS_15)

print("gd for VGS = 0.3 V:")
print(gd_03)

print("gd for VGS = 0.6 V:")
print(gd_06)

print("gd for VGS = 0.9 V:")
print(gd_09)

print("gd for VGS = 1.5 V:")
print(gd_15)


# --------------------------------
# ro at highest VGS = 1.5 V
# --------------------------------

# Take gd at the last VDS point
gd_sat = gd_15[-1]

ro = 1 / gd_sat

# Convert ohm.um to kOhm.um
ro_kohm_um = ro / 1000

print("gd in saturation at VGS = 1.5 V =", gd_sat, "S/um")
print("ro =", ro_kohm_um, "kOhm.um")