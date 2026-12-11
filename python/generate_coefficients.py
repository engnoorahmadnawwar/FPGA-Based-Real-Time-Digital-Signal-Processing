
import numpy as np
from scipy.signal import firwin
from pathlib import Path

# Filter specifications
fs = 1000
cutoff_frequency = 20
num_taps = 51

# Generate FIR coefficients
coefficients = firwin(
    num_taps,
    cutoff_frequency,
    fs=fs,
    window="hamming"
)

# Convert floating-point coefficients to Q1.15
scale = 2**15

fixed_coefficients = np.round(
    coefficients * scale
).astype(int)

fixed_coefficients = np.clip(
    fixed_coefficients, -32768, 32767
)

# Generate VHDL package
project_folder = Path(__file__).resolve().parent.parent
output_folder = project_folder / "vhdl"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "fir_coeff_pkg.vhd"

with open(output_file, "w") as file:
    file.write("library IEEE;\n")
    file.write("use IEEE.STD_LOGIC_1164.ALL;\n")
    file.write("use IEEE.NUMERIC_STD.ALL;\n\n")

    file.write("package fir_coeff_pkg is\n")

    file.write(
        "    type coeff_array_t is array (0 to 50) "
        "of SIGNED(15 downto 0);\n\n"
    )

    file.write("    constant FIR_COEFFS : coeff_array_t := (\n")

    for i, coeff in enumerate(fixed_coefficients):
        comma = "," if i < num_taps - 1 else ""
        file.write(
            f"        {i} => to_signed({coeff}, 16){comma}\n"
        )

    file.write("    );\n")
    file.write("end package fir_coeff_pkg;\n")

print("FIR coefficients generated successfully!")
print("Number of coefficients:", len(fixed_coefficients))
print("Saved to:", output_file)
