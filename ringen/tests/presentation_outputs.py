import numpy as np
import serpentTools
from serpentTools.settings import rc
import glob
import matplotlib.pyplot as plt

rc["serpentVersion"] = "2.2.1"

results_directory = "/home/aurja130/SERPENT_inputs/presentation/perturbed/"
file_ending= "_res.m"
result_files = sorted(glob.glob(results_directory + "*" + file_ending))
results = [serpentTools.read(result_file) for result_file in result_files]

# Extract k-eff values
impKeff_array = np.array([res.resdata['impKeff'] for res in results])

# Plot histogram of k-eff values

fig, ax = plt.subplots(figsize=(16, 10))
ax.hist(impKeff_array[:, 0], bins=5, color='skyblue', edgecolor='black')
ax.set_title(f'Samples = {len(impKeff_array[:, 0])}, Average = {round(np.mean(impKeff_array[:, 0]), 5)}, SD = {round(np.std(impKeff_array[:, 0]), 5)}', fontsize=28)
ax.set_xlabel('Implicit k-eff', fontsize=24)
ax.set_ylabel('Frequency', fontsize=24)
ax.tick_params(axis='both', which='major', labelsize=14)


plt.show()