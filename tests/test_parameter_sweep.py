import csv
from pathlib import Path

from src.parameter_sweep import ParameterSweep


def test_generate_netlist(tmp_path, monkeypatch):

    monkeypatch.chdir(tmp_path)

    sweep = ParameterSweep()
    netlist_path = sweep.generate_netlist("5u")

    assert netlist_path.exists()

    content = netlist_path.read_text()

    assert "W=5u" in content
    assert "L=1u" in content
    assert ".model NMOS" in content


def test_generate_netlist_widths(tmp_path, monkeypatch):

    monkeypatch.chdir(tmp_path)

    sweep = ParameterSweep()

    for width in ["5u", "10u", "20u"]:
        netlist_path = sweep.generate_netlist(width)
        assert netlist_path.exists()
        assert f"W={width}" in netlist_path.read_text()


def test_save_results(tmp_path, monkeypatch):

    monkeypatch.chdir(tmp_path)

    sweep = ParameterSweep()

    sweep.results = [
        {
            "width": "5u",
            "m1_current": 0.0001,
            "m2_current": 0.000105481,
            "mismatch": 5.481
        }
    ]

    sweep.save_results()

    output_file = Path("simulations/parameter_sweep/results.csv")

    assert output_file.exists()

    with output_file.open() as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["width"] == "5u"
    assert float(rows[0]["mismatch"]) == 5.481
