# Analog Layout Automation Framework

A Python-based framework for automating selected tasks in Analog Integrated Circuit (IC) design, simulation, and layout development.

## Project Overview

This project aims to develop a modular automation framework that simplifies repetitive tasks in analog circuit design and layout workflows.

The framework will progressively integrate Python-based automation with circuit simulation and layout verification tools.

## Objectives

- Automate SPICE netlist generation.
- Support analog circuit simulation using ngspice.
- Analyze simulation results using Python.
- Develop automated layout generation workflows.
- Support Design Rule Check (DRC) and Layout Versus Schematic (LVS) verification.
- Generate simulation reports and visualizations.

## Technology Stack

- **Programming Language:** Python 3.12
- **Numerical Computing:** NumPy
- **Data Analysis:** Pandas
- **Visualization:** Matplotlib
- **Configuration:** PyYAML
- **Testing:** Pytest
- **Version Control:** Git and GitHub
- **Circuit Simulation:** ngspice (planned integration)
- **Layout Tools:** Magic and Netgen (planned integration)

## Project Structure

```text
analog-layout-automation/
│
├── circuits/
├── docs/
├── layouts/
├── scripts/
├── simulations/
├── src/
│   └── main.py
├── verification/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/anubhav-187/analog-layout-automation.git
cd analog-layout-automation
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Framework

```bash
python src/main.py
```

## Development Roadmap

- [x] Project structure and environment setup
- [x] Python dependency installation
- [x] Initial Git repository setup
- [ ] SPICE netlist generation
- [ ] Automated circuit simulation
- [ ] Simulation data analysis
- [ ] Analog layout automation
- [ ] DRC and LVS verification
- [ ] Automated report generation

## Project Status

**Currently under development.**

This framework is being developed incrementally, with individual modules tested and integrated as the project progresses.

## Author

**Anubhav Kumar Jha**

Electronics and Communication Engineering

GitHub: [https://github.com/anubhav-187](https://github.com/anubhav-187)
