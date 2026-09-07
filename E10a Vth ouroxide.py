import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv("idvg vth not default.csv")

Vgs = data.iloc[:, 0]
Id = data.iloc[:, 1]

# Linear region
mask = (Vgs >= 1.0) & (Vgs <= 2.0)

x = Vgs[mask]
y = Id[mask]

# Linear fit
m, c = np.polyfit(x, y, 1)

# VTH = x-intercept
Vth = -c / m

print("VTH =", Vth, "V")

# Extrapolated line
x_ext = np.linspace(Vth, 2.0, 100)
y_ext = m * x_ext + c

# Graph
plt.plot(Vgs, Id, label="ID-VGS")
plt.plot(x_ext, y_ext, "--", label="Linear extrapolation")
plt.axhline(0, linestyle="--")
plt.axvline(Vth, linestyle="--", label=f"VTH = {Vth:.4f} V")
plt.scatter(Vth, 0)

plt.xlabel("VGS (V)")
plt.ylabel("ID (A/um)")
plt.title("VTH by Linear Extrapolation")
plt.grid(True)
plt.legend()
plt.show()