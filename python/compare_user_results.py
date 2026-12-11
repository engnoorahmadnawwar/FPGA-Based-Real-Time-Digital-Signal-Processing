import numpy as np
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
results_folder = project_folder / "results"

scale = 2**14
coeff_scale = 2**15

# Load user input
input_samples = np.loadtxt(
    results_folder / "user_input_q214.txt",
    dtype=np.int64
)

# Load FIR coefficients
from scipy.signal import firwin

coefficients = firwin(
    numtaps=51,
    cutoff=20,
    fs=1000,
    window="hamming"
)

fixed_coefficients = np.round(
    coefficients * coeff_scale
).astype(np.int64)

# Python fixed-point reference model
full_output = np.convolve(
    input_samples,
    fixed_coefficients
)

python_output = np.right_shift(
    full_output,
    15
)

python_output = np.clip(
    python_output,
    -32768,
    32767
)

python_output = python_output.astype(np.int64)

# Load VHDL output
vhdl_output = np.loadtxt(
    results_folder / "user_vhdl_output.txt",
    dtype=np.int64
)

# Save Python expected output
np.savetxt(
    results_folder / "python_user_expected.txt",
    python_output,
    fmt="%d"
)

# Compare
print("\n===== User Signal: Python vs VHDL =====")

print("Input samples:", len(input_samples))
print("Python output samples:", len(python_output))
print("VHDL output samples:", len(vhdl_output))

if len(python_output) != len(vhdl_output):
    print("\nFAIL: Output lengths do not match!")

else:
    errors = np.abs(python_output - vhdl_output)

    max_error = np.max(errors)
    mse = np.mean(errors.astype(float) ** 2)
    mismatches = np.count_nonzero(errors)

    print("Maximum Absolute Error:", max_error)
    print("MSE:", mse)
    print("Mismatches:", mismatches)

    if mismatches == 0:
        print("\nPASS: Python and VHDL outputs match exactly!")
    else:
        print("\nFAIL: Outputs do not match!")