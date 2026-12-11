
import numpy as np
import matplotlib.pyplot as plt

from scipy.signal import firwin, lfilter, freqz

# =====================================
# 1. SIGNAL PARAMETERS
# =====================================

fs = 1000
duration = 1
signal_frequency = 5

np.random.seed(42)

t = np.arange(0, duration, 1/fs)

# =====================================
# 2. GENERATE INPUT SIGNAL
# =====================================

clean_signal = np.sin(2 * np.pi * signal_frequency * t)

noise = 0.5 * np.random.randn(len(t))

noisy_signal = clean_signal + noise

# =====================================
# 3. DESIGN FIR LOW PASS FILTER
# =====================================

num_taps = int(input("Enter number of filter taps (odd number): "))

if num_taps <= 0 or num_taps % 2 == 0:
    raise ValueError("Number of taps must be a positive odd number.")
cutoff_frequency = float(input("Enter cutoff frequency (Hz): "))

if not 0 < cutoff_frequency < fs / 2:
    raise ValueError("Cutoff frequency must be between 0 and Nyquist frequency.")

coefficients = firwin(
    num_taps,
    cutoff_frequency,
    fs=fs,
    window="hamming"
)

print("FIR Filter Coefficients:")
print(coefficients)

print("\nNumber of coefficients:", len(coefficients))

# =====================================
# 4. APPLY FIR FILTER
# =====================================

filtered_signal = lfilter(
    coefficients,
    1.0,
    noisy_signal
)

# =====================================
# 5. FREQUENCY RESPONSE
# =====================================

frequencies, response = freqz(
    coefficients,
    worN=2048,
    fs=fs
)

# =====================================
# 6. VISUALIZE RESULTS
# =====================================

plt.figure(figsize=(12, 9))

plt.subplot(3, 1, 1)
plt.plot(t, clean_signal, label="Clean Signal")
plt.plot(t, noisy_signal, alpha=0.5, label="Noisy Signal")
plt.title("Original and Noisy Signals")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()

plt.subplot(3, 1, 2)
plt.plot(t, filtered_signal, label="Filtered Signal")
plt.plot(t, clean_signal, alpha=0.5, label="Clean Signal")
plt.title("FIR Filter Output")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()

plt.subplot(3, 1, 3)
plt.plot(frequencies, 20 * np.log10(
    np.maximum(np.abs(response), 1e-10)
))

plt.axvline(
    cutoff_frequency,
    color="red",
    linestyle="--",
    label=f"Cutoff Frequency = {cutoff_frequency} Hz"
)

plt.legend()
plt.title(
    f"FIR Frequency Response "
    f"(Cutoff = {cutoff_frequency} Hz, Taps = {num_taps})"
)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude (dB)")
plt.xlim(0, 100)
plt.grid()

plt.tight_layout()
plt.show()
