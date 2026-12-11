
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
results_folder = project_folder / "results"

# Filter specifications
sampling_frequency = 1000
scale = 2**14
group_delay = 25

# Load original input signal
input_signal = np.loadtxt(
    results_folder / "user_input_q214.txt",
    dtype=np.int64
) / scale

# Load VHDL filtered output
filtered_signal = np.loadtxt(
    results_folder / "user_vhdl_output.txt",
    dtype=np.int64
) / scale

# Check output length
expected_length = len(input_signal) + 50

if len(filtered_signal) != expected_length:
    raise ValueError(
        f"Expected {expected_length} output samples, "
        f"but found {len(filtered_signal)}."
    )

# Time axes
input_time = np.arange(len(input_signal)) / sampling_frequency

output_time = (
    np.arange(len(filtered_signal)) / sampling_frequency
)

# Align filtered output to compensate for group delay
aligned_filtered = filtered_signal[
    group_delay : group_delay + len(input_signal)
]

# Create plots
fig, axes = plt.subplots(2, 1, figsize=(12, 9))

# Plot 1: Full VHDL output
axes[0].plot(
    output_time,
    filtered_signal,
    label="Full VHDL Filtered Output"
)

axes[0].set_title("Complete FIR Filter Output")
axes[0].set_xlabel("Time (seconds)")
axes[0].set_ylabel("Amplitude")
axes[0].grid(True)
axes[0].legend()

# Plot 2: Input vs aligned filtered output
axes[1].plot(
    input_time,
    input_signal,
    label="Original Input Signal"
)

axes[1].plot(
    input_time,
    aligned_filtered,
    label="Filtered Signal (Delay Compensated)"
)

axes[1].set_title("Input Signal vs Filtered Signal")
axes[1].set_xlabel("Time (seconds)")
axes[1].set_ylabel("Amplitude")
axes[1].grid(True)
axes[1].legend()

plt.tight_layout()

# Save figure
output_image = results_folder / "user_signal_filtering.png"

plt.savefig(
    output_image,
    dpi=300,
    bbox_inches="tight"
)

print("User signal plots generated successfully!")
print("Input samples:", len(input_signal))
print("Filtered samples:", len(filtered_signal))
print("Group delay:", group_delay, "samples")
print("Saved plot to:", output_image)

plt.show()
