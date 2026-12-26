# Lab 09 · How noisy is POMM?
# Run from the Lab09 folder:  python pomm_noise.py
# Write each step under its comment. Run after every step.

# ---------------------------------------------------------------- In class

import numpy as np
import matplotlib.pyplot as plt
import math

# Step 1. Import NumPy and Matplotlib. Read columns 2, 8 and 10 with np.loadtxt.
#         Print the shape and the first three rows.
data = np.loadtxt("data/POMM.NA.tenv3", skiprows=1, usecols=(2, 8, 10))
print(data.shape)
print(data[:3])
# print(np.unique(np.loadtxt("data/POMM.NA.tenv3", skiprows=1, usecols=7)))
# shows unique rows

# Step 2. Make year, east_mm and north_mm from the three columns.
year = data[:, 0]
east_mm = data[:, 1] * 1000
north_mm = data[:, 2] * 1000

# Step 3. Keep the days before the earthquake (year < 2004.742).
#         Make t and east. Print how many days, and the first and last year.
before = year < 2004.742
print(before.sum())
t = year[before]
east = east_mm[before]
print(t[0], t[-1])

# Step 4. Plot east against t. Save results/east_raw.png.
plt.plot(t, east, ".", markersize=2)
plt.xlabel("years")
plt.ylabel("east possition")
plt.title("East position over the years")
plt.savefig("results/east_raw.png")
plt.close()

# Step 5. Fit a straight line with np.polyfit. Print slope and intercept.
slope, intercept = np.polyfit(t, east, 1)
print("Slope:", slope)
print("Intercept (mm)", intercept)

# Step 6. Make trend and residual. Plot the residual. Save results/east_residual.png.
trend = slope * t + intercept
residual = east - trend
plt.plot(t, residual, ".", markersize=2)
plt.axhline(0, color="black")
plt.xlabel("years")
plt.ylabel("residual")
plt.title("Residual position over the years")
plt.savefig("results/east_residual.png")
plt.close()

# Step 7. Print the standard deviation of east and of residual.
print("Std of raw east (mm):", np.std(east))
print("Std of detrended east (mm):", np.std(residual))

# Step 8. Add assert checks for the slope and the residual standard deviation.


# ---------------------------------------------------------------- Homework

# H1. Write detrend(t, x) and test it on hand-worked examples.
def detrend(t, x):
    slope, intercept = np.polyfit(t, x, 1)
    trend = slope * t + intercept
    residual = x - trend
    return slope, intercept, residual

t1 = np.array([0.0, 1.0, 2.0])
x1 = np.array([1.0, 3.0, 5.0])
s1, b1, r1 = detrend(t1, x1)
assert abs(s1 - 2.0) < 1e-9
assert abs(b1 - 1.0) < 1e-9
assert np.all(np.abs(r1) < 1e-9)

t2 = np.array([0.0, 1.0, 2.0])
x2 = np.array([1.0, 4.0, 5.0])
s2, b2, r2 = detrend(t2, x2)
assert abs(s2 - 2.0) < 1e-9
assert abs(b2 - 4 / 3) < 1e-9
assert abs(np.std(r2) - 0.4714) < 0.0001

s_e, b_e, r_e = detrend(t, east)
assert abs(np.std(r_e) - np.std(residual)) < 1e-9

# H2. Detrend the North component with your function. Save results/north_residual.png.
north = north_mm[before]
slope_n, intercept_n, residual_n = detrend(t, north)
print("North slope (mm/yr):", slope_n)
print("Std of raw north (mm):", np.std(north))
print("Std of detrended north (mm):", np.std(residual_n))
plt.plot(t, residual_n, ".", markersize=2)
plt.axhline(0, color="black")
plt.xlabel("years")
plt.ylabel("residual")
plt.title("Residual position over the years")
plt.savefig("results/north_residual.png")
plt.close()

# H3. Divide the Lab 07 offsets by your standard deviations.
offset_ratio_east = 37.706/np.std(residual)
offset_ratio_north = 10.535/np.std(residual_n)
print("Ratio of east offsets:", offset_ratio_east)
print("Ratio of north offsets:", offset_ratio_north)

# H4. Read data/CRBT.NA.tenv3 and keep the days from 2005.0 onward. Detrend east and north
#     with your function. Plot both residuals. Save results/crbt_residual.png.
data_c = np.loadtxt("data/CRBT.NA.tenv3", skiprows=1, usecols=(2, 8, 10))
year_c = data_c[:, 0]
east_c_mm = data_c[:, 1] * 1000
north_c_mm = data_c[:, 2] * 1000
print(data_c.shape)
print(data_c[:3])
after = year_c >= 2005.0
print(after.sum())
tc = year_c[after]
east_c = east_c_mm[after]
north_c = north_c_mm[after]
print(tc[0], tc[-1])
slope_c_e, intercept_c_e, residual_c_e = detrend(tc, east_c)
slope_c_n, intercept_c_n, residual_c_n = detrend(tc, north_c)
print("East slope (mm/yr):", slope_c_e)
print("Std of raw east (mm):", np.std(east_c))
print("Std of detrended east (mm):", np.std(residual_c_e))
print("North slope (mm/yr):", slope_c_n)
print("Std of raw north (mm):", np.std(north_c))
print("Std of detrended north (mm):", np.std(residual_c_n))
plt.plot(tc, residual_c_e, ".", markersize=2, label="east")
plt.plot(tc, residual_c_n, ".", markersize=2, label="north")
plt.axhline(0, color="black")
plt.xlabel("year")
plt.ylabel("residual")
plt.title("CRBT residuals from 2005 onward")
plt.legend()
plt.savefig("results/crbt_residual.png")
plt.close()
assert abs(slope_c_e - (-26.878)) < 0.01
assert abs(slope_c_n - 34.763) < 0.01
assert abs(np.std(residual_c_e) - 2.486) < 0.01
assert abs(np.std(residual_c_n) - 2.842) < 0.01
print("CRBT checks passed.")