# FPGA-Based Real-Time Digital Signal Processing

## Project Overview

This project implements and verifies a Finite Impulse Response (FIR) Low-Pass Filter using VHDL and Python.

The main objective is to design a digital filter that reduces noise from a sampled signal while preserving the original signal components.

Python is used to generate test signals, calculate FIR coefficients, and create a fixed-point reference model. VHDL is used to implement the FIR filter and simulate its behavior using GHDL.

## Project Objectives

- Generate a clean sine wave and add Gaussian noise.
- Design a 51-tap FIR Low-Pass Filter.
- Convert filter coefficients into fixed-point representation.
- Implement the FIR filter using VHDL.
- Simulate the design using GHDL.
- Compare VHDL output against a Python fixed-point reference.
- Evaluate filtering performance using Signal-to-Noise Ratio (SNR).

## System Specifications

| Parameter | Value |
|---|---|
| Sampling Frequency | 1000 Hz |
| Input Signal Frequency | 5 Hz |
| Filter Type | FIR Low-Pass |
| Cutoff Frequency | 20 Hz |
| Number of Taps | 51 |
| Window Function | Hamming |
| Input Format | Q2.14 |
| Coefficient Format | Q1.15 |
| Accumulator Width | 40 bits |
| FIR Group Delay | 25 samples |

## Tools and Technologies

- VHDL
- Python
- NumPy
- SciPy
- Matplotlib
- GHDL
- GTKWave

## Project Structure

```text
FPGA-Based Real-Time Digital Signal Processing/
│
├── python/
│   ├── generate_coefficients.py
│   ├── generate_test_signal.py
│   ├── compare_results.py
│   ├── compare_noisy_results.py
│   ├── analyze_filter_performance.py
│   └── filter_design.py
├── vhdl/
│   ├── fir_coeff_pkg.vhd
│   ├── fir_filter.vhd
│   ├── fir_testbench.vhd
│   └── fir_noisy_testbench.vhd
│
├── results/
│   ├── waveforms/
│   ├── noisy_signal_plot.png
│   ├── input_signal_comparison.png
│   ├── filtered_signal_comparison.png
│   └── verification output files
│
├── README.md
├── requirements.txt
└── .gitignore
```

## FIR Filter Design

The filter uses the following FIR equation:

\[
y[n] = \sum_{k=0}^{50} b[k]x[n-k]
\]

Where:

- \(x[n]\) is the input signal.
- \(b[k]\) represents the FIR filter coefficients.
- \(y[n]\) is the filtered output.

The coefficients are generated in Python using SciPy's `firwin` function with a Hamming window.

They are then quantized into Q1.15 fixed-point format for the VHDL implementation.

The VHDL design uses a 40-bit accumulator and applies an arithmetic right shift to convert the accumulated result back to the output fixed-point format. The output is also saturated to the signed 16-bit range.

## Verification and Testing

The project includes two main verification tests.

### 1. Impulse Response Test

An impulse signal is applied to the FIR filter to verify its response against the Python-generated reference.

### 2. Noisy Signal Test

A 5 Hz sine wave is combined with Gaussian noise and converted into Q2.14 fixed-point samples.

The samples are then processed by the VHDL FIR filter.

The VHDL output is compared against an independently calculated Python fixed-point reference model.

### Python vs VHDL Results

| Metric | Result |
|---|---:|
| Input Samples | 1000 |
| Output Samples | 1050 |
| Maximum Absolute Error | 0 |
| Mean Squared Error | 0.0 |
| Mismatched Samples | 0 |

**Verification Result: PASS — Python and VHDL outputs match exactly.**

## Filter Performance

The filtering performance is evaluated using Signal-to-Noise Ratio (SNR).

| Metric | Result |
|---|---:|
| Input SNR | 3.41 dB |
| Output SNR | 17.63 dB |
| SNR Improvement | 14.21 dB |

The results show that the FIR filter improves the signal quality while preserving the main 5 Hz signal component.

The comparison accounts for the 25-sample group delay of the 51-tap linear-phase FIR filter.

## Results

The `results/` directory contains generated signals, simulation outputs, and plots used to evaluate the filter.

The waveform files can be inspected using GTKWave.

## Limitations

- The design has been functionally simulated using GHDL.
- No physical FPGA board was used.
- Hardware resource utilization and timing closure have not been evaluated.
- The current testbench applies one input sample per simulation clock cycle; the simulation clock period does not represent a validated 1 kHz hardware sampling interface.

## Future Improvements

- Implement and test the design on a physical FPGA board.
- Evaluate FPGA resource utilization.
- Perform hardware timing analysis.
- Add a configurable input-valid interface.
- Test the filter with different signal frequencies and noise levels.
## Results and Visualizations

### 1. Input Signal and Noise

This figure illustrates the original clean signal and the noisy signal after adding Gaussian noise.

![Input Signal Comparison](results/input_signal_comparison.png)

### 2. FIR Filter Output

This figure demonstrates the FIR low-pass filter performance by comparing the filtered output with the original clean signal.

![Filtered Signal Comparison](results/filtered_signal_comparison.png)

### 3. Noisy Signal Visualization

This figure presents the noisy input signal used during the filtering experiment.

![Noisy Signal Output](results/noisy_signal_plot.png)
## How to Run the Project

### Prerequisites

Make sure the following tools are installed:

- Python 3
- GHDL (VHDL simulator)
- GTKWave (optional, for waveform inspection)

Install the required Python libraries:

```powershell
python -m pip install -r requirements.txt
```

### Step 1: Generate FIR Coefficients

Run the following command from the project root directory:

```powershell
python python/generate_coefficients.py
```

This generates the fixed-point FIR coefficients and creates the VHDL package `vhdl/fir_coeff_pkg.vhd`.

### Step 2: Generate the Test Signal

```powershell
python python/generate_test_signal.py
```

This generates a 5 Hz sine wave, adds Gaussian noise, converts the noisy samples into Q2.14 format, and saves the input files in the `results/` directory.

### Step 3: Compile and Simulate the VHDL Design

Open the MSYS2 UCRT64 terminal and navigate to the project directory.

Compile the VHDL files:

```bash
ghdl -a --std=08 vhdl/fir_coeff_pkg.vhd
ghdl -a --std=08 vhdl/fir_filter.vhd
ghdl -a --std=08 vhdl/fir_noisy_testbench.vhd
```

Elaborate the testbench:

```bash
ghdl -e --std=08 fir_noisy_testbench
```

Run the simulation:

```bash
ghdl -r --std=08 fir_noisy_testbench --stop-time=11000ns
```

The simulation processes 1000 input samples and flushes the FIR filter with 50 additional zero samples. The output is saved to:

```text
results/vhdl_noisy_output.txt
```

### Step 4: Verify Python and VHDL Results

Return to PowerShell and run:

```powershell
python python/compare_noisy_results.py
```

This compares the VHDL output against an independently calculated Python fixed-point reference model.

A successful verification should report:

- Maximum Absolute Error: 0
- Mean Squared Error: 0.0
- Mismatched Samples: 0

### Step 5: Analyze Filter Performance

```powershell
python python/analyze_filter_performance.py
```

This calculates the input and output Signal-to-Noise Ratio (SNR), evaluates the filtering improvement, and generates comparison plots in the `results/` directory.

**Note:** The simulation and performance results correspond to the deterministic test signal and noise configuration used in this project.
## Project Status

Functional VHDL simulation and Python fixed-point verification completed.
## Author

Noorhan Ahmed Fadil Nawwar


