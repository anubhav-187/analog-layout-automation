import subprocess
import argparse
from pathlib import Path
from result_analyzer import SimulationResultAnalyzer


class SpiceSimulator:

    def __init__(self, netlist_path):
        self.netlist_path = Path(netlist_path)

    def run_simulation(self):

        if not self.netlist_path.exists():
            raise FileNotFoundError(
                f"Netlist not found: {self.netlist_path}"
            )

        result = subprocess.run(
            ["ngspice", "-b", str(self.netlist_path)],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            print("Simulation failed!")
            print(result.stderr)
            return False

        print("Simulation successful!")
        print("\n===== NGSPICE OUTPUT =====")

        analyzer = SimulationResultAnalyzer(result.stdout)
        analyzer.display_current_mirror_results()

        return True


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Analog Circuit Simulation Framework"
    )

    parser.add_argument(
        "circuit",
        choices=["nmos", "pmos", "generated"],
        help="Select circuit type"
    )

    args = parser.parse_args()

    netlist_files = {
        "nmos": "circuits/nmos_current_mirror.cir",
        "pmos": "circuits/pmos_current_mirror.cir",
        "generated": "circuits/generated_nmos_mirror.cir"
    }

    netlist_path = netlist_files[args.circuit]

    simulator = SpiceSimulator(netlist_path)
    simulator.run_simulation()
