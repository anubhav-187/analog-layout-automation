import subprocess
import csv
from pathlib import Path
import matplotlib.pyplot as plt

from src.result_analyzer import SimulationResultAnalyzer


class ParameterSweep:

    def __init__(self):
        self.widths = ["5u", "10u", "20u"]
        self.results = []

    def generate_netlist(self, width):

        netlist = f"""
* NMOS Current Mirror - Parameter Sweep

VDD vdd 0 DC 5
IREF vdd vbias DC 100u

M1 vbias vbias 0 0 NMOS W={width} L=1u
M2 vout vbias 0 0 NMOS W={width} L=1u

RLOAD vdd vout 10k

.model NMOS NMOS (LEVEL=1 VTO=0.7 KP=200u LAMBDA=0.02)

.OP
.END
"""

        output_dir = Path("simulations/parameter_sweep")
        output_dir.mkdir(parents=True, exist_ok=True)

        netlist_path = output_dir / f"nmos_mirror_{width}.cir"
        netlist_path.write_text(netlist)

        return netlist_path

    def run_simulation(self, netlist_path):

        result = subprocess.run(
            ["ngspice", "-b", str(netlist_path)],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            print(f"Simulation failed: {netlist_path}")
            print(result.stderr)
            return None

        return result.stdout

    def analyze_results(self, output, width):

        analyzer = SimulationResultAnalyzer(output)

        m1_current = analyzer.get_mosfet_parameter("M1", "id")
        m2_current = analyzer.get_mosfet_parameter("M2", "id")
        mismatch = analyzer.calculate_current_mismatch()

        if m1_current is None or m2_current is None or mismatch is None:
            print(f"Could not analyze results for width {width}")
            return

        self.results.append({
            "width": width,
            "m1_current": abs(m1_current),
            "m2_current": abs(m2_current),
            "mismatch": mismatch
        })

    def save_results(self):

        output_file = Path("simulations/parameter_sweep/results.csv")
        output_file.parent.mkdir(parents=True, exist_ok=True)

        with output_file.open("w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "width",
                    "m1_current",
                    "m2_current",
                    "mismatch"
                ]
            )

            writer.writeheader()
            writer.writerows(self.results)

        print(f"\nResults saved to: {output_file}")

    def generate_graph(self):

        widths = [result["width"] for result in self.results]
        mismatches = [result["mismatch"] for result in self.results]

        plt.figure(figsize=(8, 5))

        plt.plot(
            widths,
            mismatches,
            marker="o",
            linewidth=2
        )

        plt.xlabel("MOSFET Width")
        plt.ylabel("Current Mismatch (%)")
        plt.title("Current Mirror Parameter Sweep")

        plt.grid(True)
        plt.tight_layout()

        graph_path = Path(
            "simulations/parameter_sweep/mismatch_vs_width.png"
        )

        plt.savefig(graph_path, dpi=300)
        plt.close()

        print(f"Graph saved to: {graph_path}")

    def run_sweep(self):

        print("Starting NMOS Parameter Sweep...\n")

        self.results = []

        for width in self.widths:

            print(f"Testing MOSFET Width: {width}")

            netlist_path = self.generate_netlist(width)

            output = self.run_simulation(netlist_path)

            if output is not None:
                self.analyze_results(output, width)

        if self.results:

            self.save_results()
            self.generate_graph()

            print("\n===== PARAMETER SWEEP RESULTS =====")

            for result in self.results:
                print(
                    f"Width: {result['width']} | "
                    f"Mismatch: {result['mismatch']:.3f}%"
                )

        else:
            print("No simulation results available.")


if __name__ == "__main__":

    sweep = ParameterSweep()
    sweep.run_sweep()
