
import re


class SimulationResultAnalyzer:

    def __init__(self, simulation_output):
        self.output = simulation_output

    def get_node_voltage(self, node_name):

        pattern = rf"^\s*{node_name}\s+([-+]?\d*\.?\d+e[-+]?\d+)"

        match = re.search(
            pattern,
            self.output,
            re.IGNORECASE | re.MULTILINE
        )

        if match:
            return float(match.group(1))

        return None

    def get_source_current(self, source_name):

        pattern = rf"^\s*{source_name}#branch\s+([-+]?\d*\.?\d+e[-+]?\d+)"

        match = re.search(
            pattern,
            self.output,
            re.IGNORECASE | re.MULTILINE
        )

        if match:
            return float(match.group(1))

        return None

    def display_results(self):

        vin = self.get_node_voltage("vin")
        vout = self.get_node_voltage("vout")
        current = self.get_source_current("v1")

        print("\n===== SIMULATION SUMMARY =====")
        print(f"Input Voltage  : {vin} V")
        print(f"Output Voltage : {vout} V")
        print(f"Source Current : {current} A")
        print("==============================")
