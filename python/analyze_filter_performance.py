
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
results_folder = project_folder / "results"

# Signal specifications
fs = 1000
scale = 2**14
group_delay = 25

# Load signals
clean_signal = np.loadtxt(
    results_folder / "clean_signal.txt"
)

noisy_fixed = np.loadtxt(
    results_folder / "noisy_input_q214.txt",
    dtype=np.int64
)

vhdl_fixed = np.loadtxt(
    results_folder / "vhdl_noisy_output.txt",
    dtype=np.int64
)

# Convert fixed-point values to floating point
noisy_signal = noisy_fixed / scale
filtered_signal = vhdl_fixed / scale

# Align filtered signal with original signal
# Ignore startup transient and compare valid aligned samples
start = group_delay
end = len(clean_signal) - group_delay

clean_aligned = clean_signal[start:end]
noisy_aligned = noisy_signal[start:end]

filtered_aligned = filtered_signal[
    start + group_delay : end + group_delay
]

# Calculate SNR
def calculate_snr(reference, measured):
    noise = measured - reference

    signal_power = np.mean(reference ** 2)
    noise_power = np.mean(noise ** 2)

    return 10 * np.log10(signal_power / noise_power)


input_snr = calculate_snr(
    clean_aligned,
    noisy_aligned
)

output_snr = calculate_snr(
    clean_aligned,
    filtered_aligned
)

improvement = output_snr - input_snr

# Print results
print("===== FIR Filter Performance Analysis =====")

print("Sampling Frequency:", fs, "Hz")
print("Signal Frequency: 5 Hz")
print("Cutoff Frequency: 20 Hz")
print("Number of Taps: 51")
print("Group Delay:", group_delay, "samples")

print("\nInput SNR:", round(input_snr, 2), "dB")
print("Output SNR:", round(output_snr, 2), "dB")
print("SNR Improvement:", round(improvement, 2), "dB")

if improvement > 0:
    print("\nPASS: The FIR filter improved the signal SNR!")
else:
    print("\nCHECK: No SNR improvement detected.")

# Time axis for original signals
t = np.arange(len(clean_signal)) / fs

# Plot first 0.3 seconds
samples_to_plot = 300

plt.figure(figsize=(13, 5))

plt.plot(
    t[:samples_to_plot],
    clean_signal[:samples_to_plot],
    label="Clean Signal",
    linewidth=2
)

plt.plot(
    t[:samples_to_plot],
    noisy_signal[:samples_to_plot],
    label="Noisy Input",
    alpha=0.5
)

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Original Signal vs Noisy Signal")
plt.legend()
plt.grid()
plt.tight_layout()

plt.savefig(
    results_folder / "input_signal_comparison.png"
)

# Plot aligned filtered output
plt.figure(figsize=(13, 5))

plt.plot(
    t[start:end],
    clean_aligned,
    label="Clean Signal",
    linewidth=2
)

plt.plot(
    t[start:end],
    filtered_aligned,
    label="Filtered Signal",
    alpha=0.8
)

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Clean Signal vs FIR Filtered Signal")
plt.legend()
plt.grid()
plt.tight_layout()

plt.savefig(
    results_folder / "filtered_signal_comparison.png"
)

plt.show()

print("\nPlots saved successfully!")
