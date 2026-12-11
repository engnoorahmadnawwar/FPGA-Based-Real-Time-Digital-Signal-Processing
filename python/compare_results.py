
import numpy as np
from scipy.signal import firwin
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent

vhdl_file = project_folder / "vhdl_output.txt"
expected_file = project_folder / "python_expected.txt"

# FIR specifications
fs = 1000
cutoff_frequency = 20
num_taps = 51

# Generate the same FIR coefficients used in VHDL
coefficients = firwin(
    num_taps,
    cutoff_frequency,
    fs=fs,
    window="hamming"
)

# Convert coefficients to Q1.15
scale = 2**15

fixed_coefficients = np.round(
    coefficients * scale
).astype(np.int64)

fixed_coefficients = np.clip(
    fixed_coefficients, -32768, 32767
)

# Generate expected impulse response
# Input impulse = 0.5 in Q2.14 = 8192
input_impulse = 8192

accumulator = input_impulse * fixed_coefficients

# Match VHDL arithmetic right shift by 15 bits
expected_output = accumulator >> 15

# Apply signed 16-bit saturation
expected_output = np.clip(
    expected_output, -32768, 32767
).astype(np.int64)

# Load actual VHDL output
vhdl_output = np.loadtxt(
    vhdl_file,
    dtype=np.int64
)

# Check sample count
if len(vhdl_output) != num_taps:
    raise ValueError(
        f"Expected {num_taps} samples, "
        f"but found {len(vhdl_output)}"
    )

# Save Python reference output
np.savetxt(
    expected_file,
    expected_output,
    fmt="%d"
)

# Calculate errors
error = vhdl_output - expected_output
absolute_error = np.abs(error)

max_error = np.max(absolute_error)
mse = np.mean(error.astype(np.float64) ** 2)

# Display results
print("\n===== Python vs VHDL Verification =====")

print("Number of samples:", len(vhdl_output))

print("\nFirst 10 samples:")
print("Python:", expected_output[:10])
print("VHDL:  ", vhdl_output[:10])

print("\nMaximum Absolute Error:", max_error)
print("Mean Squared Error (MSE):", mse)

if np.array_equal(vhdl_output, expected_output):
    print("\nPASS: Python and VHDL outputs match exactly!")
else:
    print("\nFAIL: Differences detected between Python and VHDL.")

    mismatch_indices = np.where(
        vhdl_output != expected_output
    )[0]

    print("Mismatched sample indices:", mismatch_indices)
    print("Python values:", expected_output[mismatch_indices])
    print("VHDL values:", vhdl_output[mismatch_indices])

print("\nPython reference saved to:", expected_file)
