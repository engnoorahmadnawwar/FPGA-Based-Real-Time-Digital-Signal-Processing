
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;
use STD.TEXTIO.ALL;

entity fir_testbench is
end fir_testbench;

architecture Simulation of fir_testbench is

    signal clk : STD_LOGIC := '0';
    signal rst : STD_LOGIC := '1';

    signal input_data : SIGNED(15 downto 0)
        := (others => '0');

    signal output_data : SIGNED(15 downto 0);

    signal output_valid : STD_LOGIC;

    -- File for saving VHDL output samples
    file output_file : text open write_mode is "vhdl_output.txt";

begin

    -- Clock generation: 10 ns period
    clk <= not clk after 5 ns;

    -- Device Under Test
    DUT: entity work.fir_filter
        port map (
            clk          => clk,
            rst          => rst,
            input_data   => input_data,
            output_data  => output_data,
            output_valid => output_valid
        );

    -- Input stimulus
    stimulus: process
    begin

        -- Reset
        rst <= '1';
        input_data <= (others => '0');

        wait for 20 ns;
        rst <= '0';

        -- Apply impulse: 0.5 in Q2.14
        wait until falling_edge(clk);
        input_data <= to_signed(8192, 16);

        -- Apply zeros after the impulse
        wait until falling_edge(clk);
        input_data <= to_signed(0, 16);

        -- Allow the filter to process all taps
        for i in 0 to 60 loop
            wait until falling_edge(clk);
        end loop;

        report "Simulation finished successfully!";

        wait;

    end process;

    -- Capture 51 output samples
    
    -- Capture 51 output samples after the impulse
    monitor: process
        variable output_line : line;
        variable sample_count : integer := 0;
    begin

        -- Wait until the impulse is applied
        wait until input_data /= to_signed(0, 16);

        loop

            wait until rising_edge(clk);
            wait for 1 ns;

            if output_valid = '1' then

                write(output_line, to_integer(output_data));
                writeline(output_file, output_line);

                sample_count := sample_count + 1;

            end if;

            if sample_count = 51 then

                report "All 51 impulse response samples saved successfully!";

                file_close(output_file);
                wait;

            end if;

        end loop;

    end process;


end Simulation;
