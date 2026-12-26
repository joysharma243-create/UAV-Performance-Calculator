
# UAV Performance Calculator

A Python-based engineering tool for preliminary multirotor UAV performance and endurance estimation.

## Project Overview

This project calculates important preliminary performance parameters of a multirotor UAV using basic aircraft and electrical engineering principles.

The calculator accepts aircraft weight, motor count, battery specifications, current consumption and maximum thrust as inputs.

## Features

- Nominal battery voltage calculation
- Battery energy estimation
- Usable battery energy calculation
- Electrical power estimation
- Theoretical flight endurance estimation
- Hover thrust per motor calculation
- Thrust-to-weight ratio calculation

## Engineering Equations

### 1. Battery Voltage

V = Number of cells × Nominal cell voltage

### 2. Battery Energy

E = Voltage × Battery capacity (Ah)

### 3. Usable Battery Energy

E_usable = E × Usable fraction

### 4. Electrical Power

P = V × I

### 5. Theoretical Endurance

Endurance (minutes) = (Usable energy / Power) × 60

### 6. Hover Thrust per Motor

Hover thrust = (Mass × Gravity) / Number of motors

### 7. Thrust-to-Weight Ratio

TWR = Maximum total thrust / Aircraft weight

## Example Input

| Parameter | Value |
|---|---:|
| Aircraft AUW | 2.5 kg |
| Motor count | 4 |
| Battery | 6S |
| Battery capacity | 10,000 mAh |
| Average total current | 30 A |
| Usable battery fraction | 0.8 |
| Maximum total thrust | 60 N |

## Example Results

| Parameter | Result |
|---|---:|
| Nominal voltage | 22.20 V |
| Battery energy | 222 Wh |
| Usable energy | 177.60 Wh |
| Electrical power | 666 W |
| Theoretical endurance | 16 minutes |
| Hover thrust per motor | 6.13 N |
| Thrust-to-weight ratio | 2.45:1 |

## How to Run

Clone the repository and open the project directory.

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Run the calculator:

```bash
python -m src.main
```

## Project Structure

```text
UAV-Performance-Calculator/
├── src/
│   ├── calculations.py
│   └── main.py
├── tests/
├── docs/
├── results/
├── images/
└── README.md
```

## Assumptions and Limitations

This calculator provides preliminary theoretical estimates.

Actual UAV performance depends on:

- Battery voltage sag and battery condition
- Battery temperature and discharge characteristics
- Motor and propeller efficiency
- ESC electrical losses
- Aircraft aerodynamic drag
- Wind and environmental conditions
- Flight profile and throttle variations
- Battery reserve requirements

The usable battery fraction is an input assumption, not a universal value.

The calculated endurance should not be treated as guaranteed flight time or used as the sole basis for flight safety decisions.

## Future Improvements

- Flight log analysis
- Motor and propeller performance modelling
- Battery discharge modelling
- Aircraft weight estimation
- Graphical user interface
- Comparison of different UAV configurations

## Technologies Used

- Python 3
- Git
- Visual Studio Code

## Author

Ayush Sharma

Aerospace & UAV Systems Engineering

## Running Unit Tests

The project includes unit tests to verify the engineering calculations.

Run the following command from the project root:

```bash
python -m unittest discover -s tests -v