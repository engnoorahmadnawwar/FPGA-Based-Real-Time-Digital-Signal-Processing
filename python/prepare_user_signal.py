
import numpy as np
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
input_file = project_folder / "input" / "user_signal.csv"
results_folder = project_folder / "results"

results_folder.mkdir(exist_ok=True)

# Fixed-point specifications
scale = 2**14
min_value = -32768 / scale
max_value = 32767 / scale

# Check input file
if not input_file.exists():
    raise FileNotFoundError(
        f"Input signal file not found: {input_file}"
    )

# Read signal samples
delimiter = "," if input_file.suffix.lower() == ".csv" else None

samples = np.loadtxt(
    input_file,
    delimiter=delimiter,
    dtype=np.float64,
    ndmin=1
)

# Validate input
if samples.ndim != 1:
    raise ValueError(
        "Input file must contain one column of signal samples."
    )

if len(samples) == 0:
    raise ValueError("Input signal is empty.")

if not np.all(np.isfinite(samples)):
    raise ValueError(
        "Input signal contains invalid values."
    )

# Check Q2.14 range
if np.any(samples < min_value) or np.any(samples > max_value):
    raise ValueError(
        f"Signal values must be between {min_value} and {max_value}."
    )

# Convert to Q2.14
fixed_samples = np.round(samples * scale).astype(np.int64)

# Save original and fixed-point samples
original_output = results_folder / "user_input_signal.txt"
fixed_output = results_folder / "user_input_q214.txt"

np.savetxt(original_output, samples, fmt="%.10f")
np.savetxt(fixed_output, fixed_samples, fmt="%d")

print("User signal prepared successfully!")
print("Number of samples:", len(samples))
print("Minimum amplitude:", np.min(samples))
print("Maximum amplitude:", np.max(samples))
print("Fixed-point format: Q2.14")
print("Saved original signal to:", original_output)
print("Saved fixed-point samples to:", fixed_output)
