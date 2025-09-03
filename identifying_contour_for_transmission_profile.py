import numpy as np
import matplotlib.pyplot as plt

# Load data from text files
data1 = np.loadtxt('output_T_Q_eta_1.12_lambda_.1677.txt')  # Adjust delimiter if needed
data2 = np.loadtxt('output_sym_1.12_lambda_.16658_2000ions.txt')

# Split into x and y
x1, y1 = data1[:, 0], data1[:, 1]/1000
x2, y2 = data2[:, 0], data2[:, 1]/2000

# Plotting lines only (no markers)
plt.plot(x1, y1, label='n=1000', color='blue')
plt.plot(x2, y2, label='n=2000', color='red')

# Add labels, title, legend, grid
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Comparison of Two Datasets')
plt.legend()
plt.grid(True)
plt.tight_layout()

# Show plot
plt.show()
