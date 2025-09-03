import pandas as pd
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.optimize import curve_fit

# Step 1: Load the data
df = pd.read_csv('one_rod_displaced_d_0.03r0_eta_1.12.csv', header=None)
x_data = df[0].values
y_data = df[2].values
z_data = df[4].values  # Real-valued potential V(x, y)

# Step 2: Symbolic potential with fixed r = 5
x, y = sp.symbols('x y', real=True)
i = sp.I
Z = x + i * y
A = sp.symbols('A0:16')  # A0 to A15
r_0 = 5

# Construct symbolic expression and real part
V_expr = sum((A[n] / r_0**n) * Z**n for n in range(16))
V_real = sp.re(sp.expand(V_expr))
V_real_num = sp.lambdify((x, y, *A), V_real, modules='numpy')

# Step 3: Fit the model
def model(X, *A_vals):
    x_vals, y_vals = X
    return V_real_num(x_vals, y_vals, *A_vals)

initial_guess = [1.0] * 16
params_opt, _ = curve_fit(model, (x_data, y_data), z_data, p0=initial_guess)

# Step 4: Print fitted coefficients
print("\nFitted Coefficients (r0 = 5):")
for i, val in enumerate(params_opt):
    print(f"A{i} = {val:.6e}")
    

# Step 5: Compute fitted values
z_fitted = model((x_data, y_data), *params_opt)

# Step 6: Plot original and fitted data
fig = plt.figure(figsize=(12, 6))

# Fitted potential surface
ax = fig.add_subplot(111, projection='3d')
ax.scatter(x_data, y_data, z_data, c='r', label='Original Data', alpha=0.6)
ax.scatter(x_data, y_data, z_fitted, c='b', marker='^', label='Fitted Potential', alpha=0.6)

ax.set_title('Fitted vs Original Potential (Real Part)')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('V(x, y)')
ax.legend()
plt.tight_layout()
plt.show()
