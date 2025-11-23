import numpy as np
import serpentTools
from serpentTools.settings import rc
import glob
import matplotlib.pyplot as plt
import pickle

results_directory = "/home/aurja130/SERPENT_inputs/godiva2/perturbed/"

# # reading the SERPENT result files (only run once)
# rc["serpentVersion"] = "2.2.1"
# file_ending= "_res.m"
# result_files = sorted(glob.glob(results_directory + "*" + file_ending))
# results = [serpentTools.read(result_file) for result_file in result_files]

# # dumping the result files to a pickle file (only run once)
# try:
#     with open(results_directory + 'godiva2_perturbed_results.pkl', 'wb') as f:
#         pickle.dump(results, f)
# except Exception as e:
#     print(f"Error saving pickle file: {e}")

# loading the result files from a pickle file
try:
    with open(results_directory + 'godiva2_perturbed_results.pkl', 'rb') as f:
        results = pickle.load(f)
except Exception as e:
    print(f"Error loading pickle file: {e}")

# Extract k-eff values
impKeff_array = np.array([res.resdata['impKeff'] for res in results])
impKeff_SDOverRuns_EvolutionOverRuns_array = np.array([np.std(impKeff_array[:i, 0]) for i in range(1, len(impKeff_array[:, 0]) + 1)])
impKeff_AvgStatUnc_EvolutionOverRuns_array = np.array([np.average(impKeff_array[:i, 1]) for i in range(1, len(impKeff_array[:, 0]) + 1)])

# Plot histogram of k-eff values
fig, ax = plt.subplots(figsize=(16, 10))
ax.plot(impKeff_SDOverRuns_EvolutionOverRuns_array, color='red', linewidth=2, label='Evolution of SD (over runs) of implicit k_eff')
ax.plot(impKeff_AvgStatUnc_EvolutionOverRuns_array, color='blue', linewidth=2, label='Evolution of average (over runs) statistical uncertainty\n(SD reported by SERPENT for each run) of implicit k_eff')
ax.set_title(f'Npop = 40000, active cycles = 400, inactive cycles = 100', fontsize=28)
ax.set_xlabel('Number of runs', fontsize=24)
ax.set_ylabel('SD of implicit k-eff', fontsize=24)
ax.tick_params(axis='both', which='major', labelsize=14)
ax.legend(loc='lower right', fontsize=16)
plt.show()