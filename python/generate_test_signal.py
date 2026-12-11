
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
results_folder = project_folder / "results"
results_folder.mkdir(exist_ok=True)

# Signal specifications
fs = 1000
duration = 1.0
signal_frequency = 5

# Fixed-point format: Q2.14
scale = 2**14

# Generate time axis
t = np.arange(0, duration, 1/fs)

# Generate clean sine wave
clean_signal = np.sin(2 * np.pi * signal_frequency * t)

# Add Gaussian noise
np.random.seed(42)
noise = 0.5 * np.random.randn(len(t))
noisy_signal = clean_signal + noise

# Convert noisy signal to Q2.14 integers
noisy_fixed = np.round(noisy_signal * scale).astype(np.int64)

# Protect signed 16-bit range
noisy_fixed = np.clip(noisy_fixed, -32768, 32767)

# Save fixed-point input samples
input_file = results_folder / "noisy_input_q214.txt"

np.savetxt(
    input_file,
    noisy_fixed,
    fmt="%d"
)

# Save original signals for later comparison
np.savetxt(
    results_folder / "clean_signal.txt",
    clean_signal
)

np.savetxt(
    results_folder / "noisy_signal.txt",
    noisy_signal
)

# Plot clean and noisy signals
plt.figure(figsize=(12, 5))
plt.plot(t, clean_signal, label="Clean Signal")
plt.plot(t, noisy_signal, label="Noisy Signal", alpha=0.6)
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Clean Signal vs Noisy Signal")
plt.legend()
plt.grid()
plt.tight_layout()

plt.savefig(results_folder / "noisy_signal_plot.png")
plt.show()

# Display information
print("Test signal generated successfully!")
print("Sampling frequency:", fs, "Hz")
print("Signal frequency:", signal_frequency, "Hz")
print("Number of samples:", len(noisy_fixed))
print("Fixed-point format: Q2.14")
print("Saved input samples to:", input_file)
