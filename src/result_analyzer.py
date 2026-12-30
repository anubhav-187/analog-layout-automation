
import re


class SimulationResultAnalyzer:

    def __init__(self, simulation_output):
        self.output = simulation_output

    def get_node_voltage(self, node_name):

        pattern = rf"^\s*{re.escape(node_name)}\s+([-+]?\d*\.?\d+(?:e[-+]?\d+)?)"

        match = re.search(
            pattern,
            self.output,
            re.IGNORECASE | re.MULTILINE
        )

        if match:
            return float(match.group(1))

        return None

    def get_mosfet_parameter(self, device_name, parameter):

        lines = self.output.splitlines()

        for i, line in enumerate(lines):

            parts = line.split()

            if len(parts) > 1 and parts[0].lower() == "device":

                devices = [item.lower() for item in parts[1:]]

                if device_name.lower() not in devices:
                    continue

                device_index = devices.index(device_name.lower())

                for row in lines[i + 1:]:

                    values = row.split()

                    if not values:
                        continue

                    if values[0].lower() == parameter.lower():

                        if len(values) > device_index + 1:
                            return float(values[device_index + 1])

        return None
    def calculate_current_mismatch(self):

        m1_current = self.get_mosfet_parameter("m1", "id")
        m2_current = self.get_mosfet_parameter("m2", "id")

        if m1_current is None or m2_current is None:
            return None

        if m1_current == 0:
            return None

        mismatch = (
            (abs(m2_current) - abs(m1_current))
            / abs(m1_current)
        ) * 100

        return mismatch

    def display_current_mirror_results(self):

        vbias = self.get_node_voltage("vbias")
        vout = self.get_node_voltage("vout")

        m1_current = self.get_mosfet_parameter("m1", "id")
        m2_current = self.get_mosfet_parameter("m2", "id")
        mismatch = self.calculate_current_mismatch()
        print(f"Current Mismatch: {mismatch:.3f}%" if mismatch is not None else "Current Mismatch: Not available")

        print("\n===== CURRENT MIRROR SUMMARY =====")
        print(f"Bias Voltage  : {vbias} V")
        print(f"Output Voltage: {vout} V")
        print(f"M1 Current    : {m1_current} A")
        print(f"M2 Current    : {m2_current} A")
        print("==================================")

