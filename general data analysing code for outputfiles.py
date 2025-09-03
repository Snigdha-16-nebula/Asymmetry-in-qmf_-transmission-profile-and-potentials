import numpy as np
import pandas as pd
import os
from scipy.interpolate import interp1d

# === File list ===
file_list = [
    'output_0.06inwards.txt',
    'output_0.04inwards.txt',
    'output_0.03inwards.txt',
    'output_0.02inwards.txt',
    'output_0.01inwards.txt',
    'output_1.14_sym.txt',
    'output_0.02away.txt',
    'output_0.04away.txt',
    'output_0.06away.txt',
    'output_0.06_smaller.txt',
    'output_0.04smaller.txt',
    'output_0.02smaller.txt',
    'output_1.14_sym.txt',
    'output_0.02bigger.txt',
    'output_0.04_bigger.txt',
    'output_0.06_bigger.txt',
    
    ]


# === Results container ===
results_list = []
# Ensure q is unique by keeping the first occurrence only


# === Loop over each file ===
for filename in file_list:
    try:
        data = np.loadtxt(filename)
        q = data[:, 0]
        T = data[:, 1] / 1000  # Normalize

        dq = np.mean(np.diff(q))  # Average spacing in q

        Tmax_index = np.argmax(T)
        Tmax = T[Tmax_index]
        qmax = q[Tmax_index]
        
        q_unique, unique_indices = np.unique(q, return_index=True)
        q = q_unique
        T = T[unique_indices]
        interp = interp1d(q, T, kind='cubic', fill_value="extrapolate")
        T_half = Tmax / 2
        q_fine = np.linspace(q.min(), q.max(), 10000)
        T_fine = interp(q_fine)
        cross_indices = np.where(np.diff(np.sign(T_fine - T_half)))[0]

        if len(cross_indices) >= 2:
            q1 = q_fine[cross_indices[0]]
            q2 = q_fine[cross_indices[-1]]
            fwhm = abs(q2 - q1)
            resolution = qmax / fwhm if fwhm != 0 else None
        else:
            q1 = q2 = fwhm = resolution = None

        # Append results with 6 decimal precision
        results_list.append({
            'Filename': os.path.basename(filename),
            'dq': round(dq, 6),
            'Tmax': round(Tmax, 6),
            'qmax': round(qmax, 6),
            'q1': round(q1, 6) if q1 is not None else '',
            'q2': round(q2, 6) if q2 is not None else '',
            'FWHM': round(fwhm, 6) if fwhm is not None else '',
            'Resolution': round(resolution, 6) if resolution is not None else ''
        })

        print(f"✅ Processed: {filename}")

    except Exception as e:
        print(f"❌ Error processing {filename}: {e}")

# === Save to CSV ===
df = pd.DataFrame(results_list)
df.to_csv('1.142.csv', index=False)
print("\n📄 Results saved to 'all_transmission_results.csv'.")
