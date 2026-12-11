
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;

use STD.TEXTIO.ALL;

entity fir_user_testbench is
end entity;

architecture simulation of fir_user_testbench is

    signal clk          : STD_LOGIC := '0';
    signal rst          : STD_LOGIC := '1';
    signal input_data   : SIGNED(15 downto 0) := (others => '0');
    signal output_data  : SIGNED(15 downto 0);
    signal output_valid : STD_LOGIC;

    constant TAIL_SAMPLES : integer := 50;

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

    stimulus: process

        file input_file : text open read_mode is
            "results/user_input_q214.txt";

        file output_file : text open write_mode is
            "results/user_vhdl_output.txt";

        variable input_line   : line;
        variable output_line  : line;
        variable sample_value : integer;

        variable sample_count : integer := 0;

    begin

        -- Release reset
        wait until falling_edge(clk);
        rst <= '0';

        -- Read any number of user input samples
        while not endfile(input_file) loop

            readline(input_file, input_line);
            read(input_line, sample_value);

            wait until falling_edge(clk);
            input_data <= to_signed(sample_value, 16);

            wait until rising_edge(clk);
            wait for 1 ns;

            if output_valid = '1' then
                write(output_line, to_integer(output_data));
                writeline(output_file, output_line);
            end if;

            sample_count := sample_count + 1;

        end loop;

        -- Flush the FIR filter with 50 zero samples
        for i in 1 to TAIL_SAMPLES loop

            wait until falling_edge(clk);
            input_data <= (others => '0');

            wait until rising_edge(clk);
            wait for 1 ns;

            if output_valid = '1' then
                write(output_line, to_integer(output_data));
                writeline(output_file, output_line);
            end if;

        end loop;

        file_close(input_file);
        file_close(output_file);

        report "User signal simulation completed successfully!"
            severity note;

        report "Number of input samples: "
            & integer'image(sample_count)
            severity note;

        report "Number of output samples: "
            & integer'image(sample_count + TAIL_SAMPLES)
            severity note;

        wait;

    end process;

end architecture;
