# FPGA-Based Real-Time Digital Signal Processing

## Project Overview

This project implements and verifies a Finite Impulse Response (FIR) Low-Pass Filter using VHDL and Python.

The main objective is to design a digital filter that reduces noise from sampled signals while preserving the desired signal components.

Python is used to generate test signals, calculate FIR coefficients, explore configurable filter parameters, prepare user-provided input data, and create fixed-point reference models. VHDL is used to implement the FIR filter and simulate its behavior using GHDL.

The Python filter design script allows users to interactively configure the number of filter taps and cutoff frequency, validate the selected parameters, and visualize the resulting frequency response.

The project supports both predefined test signals and user-provided signals through CSV or TXT files.

## Project Objectives

- Generate a clean sine wave and add Gaussian noise.
- Design and analyze FIR Low-Pass Filters using Python.
- Allow users to configure the number of filter taps and cutoff frequency in the Python filter design script.
- Validate filter parameters to ensure valid configurations.
- Visualize the frequency response and selected cutoff frequency.
- Convert filter coefficients into fixed-point representation.
- Implement the FIR filter using VHDL.
- Simulate the design using GHDL.
- Compare VHDL output against Python fixed-point reference models.
- Evaluate filtering performance using Signal-to-Noise Ratio (SNR).
- Support external user-provided signal samples.
- Validate and convert input samples into fixed-point representation.
- Visualize original and filtered user-provided signals.

## System Specifications

| Parameter | Value |
|---|---|
| Sampling Frequency | 1000 Hz |
| Input Signal Frequency (Original Test) | 5 Hz |
| Filter Type | FIR Low-Pass |
| VHDL Baseline Cutoff Frequency | 20 Hz |
| VHDL Baseline Number of Taps | 51 |
| Python Filter Design | User-configurable |
| Window Function | Hamming |
| Input Format | Q2.14 |
| Coefficient Format | Q1.15 |
| Accumulator Width | 40 bits |
| FIR Group Delay (51 taps) | 25 samples |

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
├── input/
│   └── user_signal.csv
│
├── python/
│   ├── generate_coefficients.py
│   ├── generate_test_signal.py
│   ├── compare_results.py
│   ├── compare_noisy_results.py
│   ├── analyze_filter_performance.py
│   ├── filter_design.py
│   ├── prepare_user_signal.py
│   ├── compare_user_results.py
│   └── plot_user_results.py
│
├── vhdl/
│   ├── fir_coeff_pkg.vhd
│   ├── fir_filter.vhd
│   ├── fir_testbench.vhd
│   ├── fir_noisy_testbench.vhd
│   └── fir_user_testbench.vhd
│
├── results/
│   ├── waveforms/
│   ├── noisy_signal_plot.png
│   ├── input_signal_comparison.png
│   ├── filtered_signal_comparison.png
│   ├── user_signal_filtering.png
│   └── verification output files
│
├── README.md
├── requirements.txt
└── .gitignore
```

## FIR Filter Design

The filter uses the following FIR equation:

\[
y[n] = \sum_{k=0}^{N-1} b[k]x[n-k]
\]

Where:

- \(x[n]\) is the input signal.
- \(b[k]\) represents the FIR filter coefficients.
- \(y[n]\) is the filtered output.
- \(N\) is the number of filter taps.

The coefficients are generated in Python using SciPy's `firwin` function with a Hamming window.

They are then quantized into Q1.15 fixed-point format for the VHDL implementation.

The VHDL design uses a 40-bit accumulator and applies an arithmetic right shift to convert the accumulated result back to the output fixed-point format. The output is also saturated to the signed 16-bit range.

### Configurable Filter Parameters

The Python filter design script allows the user to select:

- Number of filter taps: must be a positive odd integer.
- Cutoff frequency: must be greater than 0 Hz and lower than the Nyquist frequency.

The script validates these parameters before generating the filter coefficients.

It also visualizes the frequency response and marks the selected cutoff frequency with a vertical reference line. The plot title displays the selected cutoff frequency and number of taps.

The generated coefficients can then be quantized into Q1.15 fixed-point format for hardware implementation.

**Note:** The interactive parameter configuration currently applies to the Python filter design script. The existing VHDL implementation and its verification workflows continue to use their established filter configuration unless the VHDL coefficient package is regenerated and the corresponding simulations are repeated.

## Verification and Testing

The project includes multiple verification workflows.

### 1. Impulse Response Test

An impulse signal is applied to the FIR filter to verify its response against the Python-generated reference.

### 2. Noisy Signal Test

A 5 Hz sine wave is combined with Gaussian noise and converted into Q2.14 fixed-point samples.

The samples are then processed by the VHDL FIR filter.

The VHDL output is compared against an independently calculated Python fixed-point reference model.

### 3. User-Defined Signal Test

The project also supports processing signal samples supplied by the user through an external CSV or TXT file.

The user-defined signal workflow includes:

- Loading signal samples from an external file.
- Validating input data and checking the supported amplitude range.
- Converting floating-point samples into Q2.14 fixed-point representation.
- Processing the samples using the VHDL FIR low-pass filter.
- Generating the complete filtered output, including the filter tail.
- Comparing VHDL results against a Python fixed-point reference model.
- Generating plots to visualize the original and filtered signals.

The current implementation accepts a single column of numerical samples and uses the existing filter configuration: 1000 Hz sampling frequency and 20 Hz cutoff frequency.

### Python vs VHDL Results — Noisy Signal Test

| Metric | Result |
|---|---:|
| Input Samples | 1000 |
| Output Samples | 1050 |
| Maximum Absolute Error | 0 |
| Mean Squared Error | 0.0 |
| Mismatched Samples | 0 |

**Verification Result: PASS — Python and VHDL outputs match exactly.**

### Python vs VHDL Results — User-Defined Signal Test

| Metric | Result |
|---|---:|
| Input Samples | 30 |
| Python Output Samples | 80 |
| VHDL Output Samples | 80 |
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

**Note:** These SNR results correspond to the deterministic noisy test signal and noise configuration used in the original experiment. They are not universal performance guarantees for arbitrary input signals.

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

### 4. User-Defined Signal Processing

This figure demonstrates the filtering results for a user-provided signal.

It includes the complete FIR output and a comparison between the original input and the filtered signal after compensating for the 25-sample group delay.

![User Signal Filtering Results](results/user_signal_filtering.png)

## Limitations

- The design has been functionally simulated using GHDL.
- No physical FPGA board was used.
- Hardware resource utilization and timing closure have not been evaluated.
- The current testbenches apply one input sample per simulation clock cycle; the simulation clock period does not represent a validated 1 kHz hardware sampling interface.
- User-provided signals must contain one column of numerical samples.
- The existing VHDL user-input workflow uses a fixed sampling frequency of 1000 Hz and a fixed cutoff frequency of 20 Hz.
- The interactive Python filter design script supports configurable filter taps and cutoff frequency, but these settings do not automatically update the VHDL coefficient package.
- Input samples must fit within the signed Q2.14 representable range.

## Future Improvements

- Implement and test the design on a physical FPGA board.
- Evaluate FPGA resource utilization.
- Perform hardware timing analysis.
- Add a configurable input-valid interface.
- Connect configurable Python filter parameters to automatic VHDL coefficient generation.
- Support configurable sampling frequencies across the complete Python and VHDL workflows.
- Test the filter with different signal frequencies and noise levels.
- Extend the user input workflow to support additional signal formats.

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

### Workflow A: Original Noisy Signal Test

#### Step 1: Generate FIR Coefficients

Run the following command from the project root directory:

```powershell
python python/generate_coefficients.py
```

This generates the fixed-point FIR coefficients and creates the VHDL package `vhdl/fir_coeff_pkg.vhd`.

#### Step 2: Generate the Test Signal

```powershell
python python/generate_test_signal.py
```

This generates a 5 Hz sine wave, adds Gaussian noise, converts the noisy samples into Q2.14 format, and saves the input files in the `results/` directory.

#### Step 3: Compile and Simulate the VHDL Design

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

#### Step 4: Verify Python and VHDL Results

Return to PowerShell and run:

```powershell
python python/compare_noisy_results.py
```

A successful verification should report:

- Maximum Absolute Error: 0
- Mean Squared Error: 0.0
- Mismatched Samples: 0

#### Step 5: Analyze Filter Performance

```powershell
python python/analyze_filter_performance.py
```

This calculates the input and output Signal-to-Noise Ratio (SNR), evaluates the filtering improvement, and generates comparison plots in the `results/` directory.

### Workflow B: User-Defined Signal Processing

#### Step 1: Prepare the Input Signal

Place your signal samples in:

```text
input/user_signal.csv
```

The file should contain one numerical sample per line, without a header.

Example:

```text
0.0
0.125
0.248
0.362
0.467
0.558
```

The input signal must fit within the supported Q2.14 amplitude range.

#### Step 2: Validate and Convert the Signal

Run from PowerShell:

```powershell
python python/prepare_user_signal.py
```

This validates the input samples and generates:

- `results/user_input_signal.txt`
- `results/user_input_q214.txt`

#### Step 3: Compile and Simulate the User Signal Testbench

Open MSYS2 UCRT64 and navigate to the project directory.

Compile:

```bash
ghdl -a --std=08 vhdl/fir_coeff_pkg.vhd
ghdl -a --std=08 vhdl/fir_filter.vhd
ghdl -a --std=08 vhdl/fir_user_testbench.vhd
```

Elaborate:

```bash
ghdl -e --std=08 fir_user_testbench
```

Run:

```bash
ghdl -r --std=08 fir_user_testbench --stop-time=2000ns
```

The testbench reads the user-provided samples, processes them through the FIR filter, and adds 50 zero samples to capture the complete filter response.

The VHDL output is saved to:

```text
results/user_vhdl_output.txt
```

#### Step 4: Verify Python and VHDL Results

Return to PowerShell and run:

```powershell
python python/compare_user_results.py
```

A successful verification should report:

- Maximum Absolute Error: 0
- Mean Squared Error: 0.0
- Mismatched Samples: 0

#### Step 5: Generate User Signal Plots

```powershell
python python/plot_user_results.py
```

This generates:

```text
results/user_signal_filtering.png
```

The figure displays the complete filtered output and the delay-compensated comparison between the original and filtered signals.

**Note:** The simulation and performance results correspond to the tested configurations and input data. The user-defined workflow currently uses the same fixed FIR coefficients and sampling frequency as the original design.

### Workflow C: Interactive FIR Filter Design

Run the following command from the project root directory:

```powershell
python python/filter_design.py
```

The script prompts the user to enter the desired number of filter taps and cutoff frequency.

Example:

```text
Enter number of filter taps (odd number): 51
Enter cutoff frequency (Hz): 50
```

The script then:

- Validates the selected number of taps.
- Checks that the cutoff frequency is within the valid range.
- Generates the FIR Low-Pass Filter coefficients using a Hamming window.
- Calculates and displays the filter frequency response.
- Marks the selected cutoff frequency on the frequency response plot.
- Displays the selected filter parameters in the plot title.

Example plot title:

```text
FIR Frequency Response (Cutoff = 50 Hz, Taps = 51)
```

Invalid configurations, such as an even number of taps or a cutoff frequency outside the valid range, are rejected with a `ValueError`.

## Project Status

Functional VHDL simulation, Python fixed-point verification, noisy signal testing, and user-defined signal processing have been completed successfully.

The Python filter design script also supports interactive configuration of filter taps and cutoff frequency, with parameter validation and frequency response visualization.

The design has been verified through simulation; physical FPGA implementation and hardware validation remain future improvements.

## Author

Noorhan Ahmed Fadil Nawwar