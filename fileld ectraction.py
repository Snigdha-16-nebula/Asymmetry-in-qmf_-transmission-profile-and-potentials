import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Ensure header=None to use default numeric column indices
df = pd.read_csv('symmetric_case_potential_output_eta_1.12.csv', header=None)

# Now this will work
x = df[0]
y = df[2]
z = df[4]

# Create the 3D plot
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(x, y, z, c='r', marker='o')

# Set axis labels
ax.set_xlabel('X Axis (Column 0)')
ax.set_ylabel('Y Axis (Column 1)')
ax.set_zlabel('Z Axis (Column 2)')
plt.title('3D Scatter Plot from CSV Data')
plt.show()
