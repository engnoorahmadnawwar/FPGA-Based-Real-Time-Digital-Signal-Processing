
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;

use work.fir_coeff_pkg.ALL;

entity fir_filter is
    Port (
        clk          : in  STD_LOGIC;
        rst          : in  STD_LOGIC;
        input_data   : in  SIGNED(15 downto 0);
        output_data  : out SIGNED(15 downto 0);
        output_valid : out STD_LOGIC
    );
end fir_filter;

architecture Behavioral of fir_filter is

    constant NUM_TAPS  : integer := 51;
    constant ACC_WIDTH : integer := 40;

    type sample_array is array (0 to NUM_TAPS-1)
        of SIGNED(15 downto 0);

    signal delay_line : sample_array :=
        (others => (others => '0'));

begin

    process(clk)

        variable acc    : SIGNED(ACC_WIDTH-1 downto 0);
        variable scaled : SIGNED(ACC_WIDTH-1 downto 0);

    begin

        if rising_edge(clk) then

            if rst = '1' then

                delay_line <= (others => (others => '0'));
                output_data <= (others => '0');
                output_valid <= '0';

            else

                acc := (others => '0');

                -- Current input sample
                acc := acc + resize(
                    input_data * FIR_COEFFS(0),
                    ACC_WIDTH
                );

                -- Previous input samples
                for i in 1 to NUM_TAPS-1 loop

                    acc := acc + resize(
                        delay_line(i-1) * FIR_COEFFS(i),
                        ACC_WIDTH
                    );

                end loop;

                -- Shift delay line
                for i in NUM_TAPS-1 downto 1 loop

                    delay_line(i) <= delay_line(i-1);

                end loop;

                delay_line(0) <= input_data;

                -- Convert fixed-point scaling
                scaled := shift_right(acc, 15);

                -- Saturation
                if scaled > to_signed(32767, ACC_WIDTH) then

                    output_data <= to_signed(32767, 16);

                elsif scaled < to_signed(-32768, ACC_WIDTH) then

                    output_data <= to_signed(-32768, 16);

                else

                    output_data <= resize(scaled, 16);

                end if;

                output_valid <= '1';

            end if;

        end if;

    end process;

end Behavioral;
