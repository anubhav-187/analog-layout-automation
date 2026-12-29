
from src.result_analyzer import SimulationResultAnalyzer


def test_get_node_voltage():

    output = """
Node Voltage
vout 5.000000e+00
vin 1.000000e+01
"""

    analyzer = SimulationResultAnalyzer(output)

    assert analyzer.get_node_voltage("vin") == 10.0
    assert analyzer.get_node_voltage("vout") == 5.0


def test_get_source_current():

    output = """
v1#branch -5.00000e-03
"""

    analyzer = SimulationResultAnalyzer(output)

    assert analyzer.get_source_current("v1") == -0.005
