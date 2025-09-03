import numpy as np
import matplotlib.pyplot as plt
import glob

# List of data files to process (adjust the path or pattern as needed)
#file_list = [
      # all matching files
file_list = glob.glob('output_*.txt')

# Output file to save x_max / FWHM ratios
output_file = 'x_over_fwhm_results.txt'

with open(output_file, 'w') as f_out:
    for filename in file_list:
        data = np.loadtxt(filename)
        x = data[:, 0]
        y = data[:, 1] / 1000  # Convert counts to transmission

        # Find max y and its index
        max_y = np.max(y)
        max_idx = np.argmax(y)
        x_max = x[max_idx]
        half_max_y = max_y / 2

        # Initialize
        left_x, right_x = None, None

        # LEFT side: from start to max_idx
        for i in range(max_idx - 1, 0, -1):
            if y[i] < half_max_y < y[i + 1]:
                x1, x2 = x[i], x[i+1]
                y1, y2 = y[i], y[i+1]
                left_x = x1 + (half_max_y - y1) * (x2 - x1) / (y2 - y1)
                break

        # RIGHT side: from max_idx to end
        for i in range(max_idx, len(y) - 1):
            if y[i] > half_max_y > y[i + 1]:
                x1, x2 = x[i], x[i+1]
                y1, y2 = y[i], y[i+1]
                right_x = x1 + (half_max_y - y1) * (x2 - x1) / (y2 - y1)
                break

        # Check if both half-max points were found
        if left_x is not None and right_x is not None:
            fwhm = right_x - left_x
            ratio = x_max / fwhm
            f_out.write(f'{filename}: x_max / FWHM = {ratio:.5f}\n')
        else:
            f_out.write(f'{filename}: FWHM could not be calculated (missing half-max)\n')

print(f"Results saved to {output_file}")
