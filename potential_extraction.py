import sympy as sp

# Declare symbolic variables
x, y, r = sp.symbols('x y r', real=True)
i = sp.I  # imaginary unit
Z = x + i*y

# Create symbolic coefficients A_0 to A_15
A = sp.symbols('A0:16')

# Build the potential: sum_{n=0}^{15} (A_n / r^n) * Z^n
V = sum((A[n] / r**n) * Z**n for n in range(16))

# Expand the potential (binomially expands (x + iy)^n)
V_expanded = sp.expand(V)

# Print result
print("Expanded V(x, y):")
sp.pprint(V_expanded, use_unicode=True)
