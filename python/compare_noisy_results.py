
import numpy as np
from scipy.signal import firwin
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
results_folder = project_folder / "results"

# FIR specifications
fs = 1000
cutoff = 20
num_taps = 51

# Fixed-point formats
input_scale = 2**14
coeff_scale = 2**15

# Recreate the same FIR coefficients
float_coefficients = firwin(
    num_taps,
    cutoff,
    fs=fs,
    window="hamming"
)

# Convert coefficients to Q1.15
fixed_coefficients = np.round(
    float_coefficients * coeff_scale
).astype(np.int64)

fixed_coefficients = np.clip(
    fixed_coefficients,
    -32768,
    32767
)

# Load input samples and VHDL output
input_samples = np.loadtxt(
    results_folder / "noisy_input_q214.txt",
    dtype=np.int64
)

vhdl_output = np.loadtxt(
    results_folder / "vhdl_noisy_output.txt",
    dtype=np.int64
)

# Generate Python fixed-point reference
# Full convolution produces 1000 + 51 - 1 = 1050 samples
accumulator = np.convolve(
    input_samples,
    fixed_coefficients
)

# Convert accumulator back to Q2.14
python_output = accumulator >> 15

# Apply signed 16-bit saturation
python_output = np.clip(
    python_output,
    -32768,
    32767
).astype(np.int64)

# Save Python reference
np.savetxt(
    results_folder / "python_noisy_expected.txt",
    python_output,
    fmt="%d"
)

# Compare Python and VHDL
print("===== Noisy Signal: Python vs VHDL =====")
print("Input samples:", len(input_samples))
print("Python output samples:", len(python_output))
print("VHDL output samples:", len(vhdl_output))

if len(python_output) != len(vhdl_output):
    print("\nERROR: Output lengths do not match!")

else:
    differences = python_output - vhdl_output

    max_error = np.max(np.abs(differences))
    mse = np.mean(differences.astype(np.float64) ** 2)
    mismatches = np.count_nonzero(differences)

    print("\nFirst 10 samples:")
    print("Python:", python_output[:10])
    print("VHDL:  ", vhdl_output[:10])

    print("\nMaximum Absolute Error:", max_error)
    print("Mean Squared Error:", mse)
    print("Mismatched samples:", mismatches)

    if mismatches == 0:
        print("\nPASS: Python and VHDL outputs match exactly!")
    else:
        print("\nCHECK: Python and VHDL outputs differ.")

print(
    "\nPython reference saved to:",
    results_folder / "python_noisy_expected.txt"
)
