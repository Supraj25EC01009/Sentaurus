import pandas as pd
import matplotlib.pyplot as plt

# Read CSV
data = pd.read_csv("idvd breakdown ouroxide.csv")

# Change these names if your CSV columns are different
V = data.iloc[:, 0]
I = data.iloc[:, 1]


# Breakdown current
I_break = 1e-6

# Find first point where current reaches 1e-6
for i in range(1, len(I)):
    if I.iloc[i] >= I_break:
        # Linear interpolation
        V1 = V.iloc[i-1]
        V2 = V.iloc[i]
        I1 = I.iloc[i-1]
        I2 = I.iloc[i]

        V_breakdown = V1 + (I_break - I1) * (V2 - V1) / (I2 - I1)
        break

print("Breakdown Voltage =", V_breakdown, "V")

# Plot
plt.figure(figsize=(7,5))
plt.plot(V, I, label="ID-VDS")
plt.axhline(I_break, linestyle="--", label="ID = 1e-6 A/um")
plt.axvline(V_breakdown, linestyle="--",
            label=f"Vbreakdown = {V_breakdown:.4f} V")

plt.scatter(V_breakdown, I_break)

plt.xlabel("VDS (V)")
plt.ylabel("ID (A/um)")
plt.title("Breakdown Characteristics")
plt.grid(True)
plt.legend()
plt.show()