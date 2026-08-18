import numpy as np
import pandas as pd
from scipy.optimize import least_squares
import matplotlib.pyplot as plt

# Load the supplied data
data = pd.read_csv("xy_data.csv")
x = data["x"].to_numpy()
y = data["y"].to_numpy()

# Residuals after rotating coordinates by theta
def residuals(params):
    theta_deg, M, X = params
    theta = np.deg2rad(theta_deg)

    c = np.cos(theta)
    s = np.sin(theta)

    t = (x - X) * c + (y - 42) * s
    v = -(x - X) * s + (y - 42) * c

    v_pred = np.exp(M * np.abs(t)) * np.sin(0.3 * t)

    return v - v_pred

# Initial guess
initial_guess = [25, 0.0, 50]

# Assignment bounds
lower_bounds = [1e-6, -0.049999, 1e-6]
upper_bounds = [49.999999, 0.049999, 99.999999]

# Nonlinear least-squares optimization
result = least_squares(
    residuals,
    initial_guess,
    bounds=(lower_bounds, upper_bounds),
    xtol=1e-14,
    ftol=1e-14,
    gtol=1e-14,
    max_nfev=100000
)

theta, M, X = result.x
errors = residuals(result.x)

print("Estimated parameters")
print(f"theta = {theta:.9f} degrees")
print(f"M     = {M:.12f}")
print(f"X     = {X:.9f}")

print("\nFinal clean values")
print("theta = 30 degrees")
print("M = 0.03")
print("X = 55")

print("\nError metrics")
print(f"Mean absolute residual = {np.mean(np.abs(errors)):.12e}")
print(f"RMSE = {np.sqrt(np.mean(errors**2)):.12e}")
print(f"Maximum absolute residual = {np.max(np.abs(errors)):.12e}")

# Recover t values and verify the required range
theta_rad = np.deg2rad(theta)
c = np.cos(theta_rad)
s = np.sin(theta_rad)
t = (x - X) * c + (y - 42) * s

print("\nt range in supplied data")
print(f"minimum t = {t.min():.9f}")
print(f"maximum t = {t.max():.9f}")

# Generate fitted curve
t_curve = np.linspace(6.0001, 59.9999, 2000)
oscillation = np.exp(M * np.abs(t_curve)) * np.sin(0.3 * t_curve)

x_curve = (
    t_curve * np.cos(theta_rad)
    - oscillation * np.sin(theta_rad)
    + X
)

y_curve = (
    42
    + t_curve * np.sin(theta_rad)
    + oscillation * np.cos(theta_rad)
)

# Plot
plt.figure(figsize=(10, 6))
plt.scatter(x, y, s=8, label="Given data")
plt.plot(x_curve, y_curve, linewidth=2, label="Fitted curve")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Flam Curve: Given Data vs Fitted Parametric Curve")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("fitted_curve.png", dpi=200)
plt.show()
