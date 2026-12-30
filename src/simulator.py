from result_analyzer import SimulationResultAnalyzer
import subprocess
from pathlib import Path


class SpiceSimulator:

    def __init__(self, netlist_path):
        self.netlist_path = Path(netlist_path)

    def run_simulation(self):

        if not self.netlist_path.exists():
            raise FileNotFoundError("Netlist not found")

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

    simulator = SpiceSimulator(
        "circuits/nmos_current_mirror.cir"
    )

    simulator.run_simulation()

