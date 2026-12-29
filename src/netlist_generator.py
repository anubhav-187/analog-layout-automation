
from pathlib import Path

def parse_value(value):
    value = str(value).strip().lower()

    multipliers = {
        "meg": 1e6,
        "k": 1e3,
        "g": 1e9,
        "m": 1e-3,
        "u": 1e-6,
        "n": 1e-9,
        "p": 1e-12
    }

    for suffix, multiplier in multipliers.items():
        if value.endswith(suffix):
            number = float(value[:-len(suffix)])
            return number * multiplier

    return float(value)

class SPICENetlistGenerator:

    def __init__(self, circuit_name):
        self.circuit_name = circuit_name
        self.components = []

    def add_voltage_source(self, name, positive, negative, voltage):
        line = f"{name} {positive} {negative} DC {voltage}"
        self.components.append(line)

    def add_resistor(self, name, node1, node2, resistance):
        if not name.startswith("R"):
            raise ValueError("Resistor name must start with R")

        if not node1 or not node2:
            raise ValueError("Node names cannot be empty")

        if node1 == node2:
            raise ValueError("Resistor cannot connect to the same node")

        value = parse_value(resistance)

        if value <= 0:
            raise ValueError("Resistance must be positive")

        line = f"{name} {node1} {node2} {resistance}"
        self.components.append(line)

    def generate_netlist(self):
        netlist = [
            self.circuit_name,
            *self.components,
            ".OP",
            ".END"
        ]

        return "\n".join(netlist)

    def save_netlist(self, filename):
        output = Path(filename)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(self.generate_netlist(), encoding="utf-8")

        print(f"Netlist generated: {output}")


def main():

    circuit = SPICENetlistGenerator("Voltage Divider Circuit")

    circuit.add_voltage_source("V1", "VIN", "0", 10)
    circuit.add_resistor("R1", "VIN", "VOUT", "1k")
    circuit.add_resistor("R2", "VOUT", "0", "1k")

    circuit.save_netlist("circuits/voltage_divider.cir")


if __name__ == "__main__":
    main()

