from src.result_analyzer import SimulationResultAnalyzer


def test_get_node_voltage():

    output = """
Node Voltage
vout 3.942573e+00
vbias 1.013072e+00
vdd 5.000000e+00
"""

    analyzer = SimulationResultAnalyzer(output)

    assert analyzer.get_node_voltage("vbias") == 1.013072
    assert analyzer.get_node_voltage("vout") == 3.942573


def test_get_mosfet_parameter():

    output = """
Mos1: Level 1 MOSfet model
device m2 m1
id 0.000105743 0.0001
vgs 1.01307 1.01307
"""

    analyzer = SimulationResultAnalyzer(output)

    assert analyzer.get_mosfet_parameter("m1", "id") == 0.0001
    assert analyzer.get_mosfet_parameter("m2", "id") == 0.000105743


def test_calculate_current_mismatch():

    output = """
Mos1: Level 1 MOSfet model
device m2 m1
id 0.000105743 0.0001
"""

    analyzer = SimulationResultAnalyzer(output)

    mismatch = analyzer.calculate_current_mismatch()

    assert round(mismatch, 3) == 5.743
