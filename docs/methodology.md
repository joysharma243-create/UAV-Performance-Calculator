
# Engineering Methodology
## UAV Performance Calculator

## 1. Objective

The objective of this project is to estimate preliminary multirotor UAV performance parameters using basic electrical and mechanical engineering principles.

The calculator focuses on battery energy, electrical power, theoretical endurance, hover thrust and thrust-to-weight ratio.

## 2. Battery Voltage

A lithium-polymer battery consists of multiple cells connected in series.

Nominal voltage is calculated as:

V = N × V_cell

Where:

- V = Nominal battery voltage (V)
- N = Number of cells connected in series
- V_cell = Nominal voltage per cell (3.7 V)

Example:

For a 6S battery:

V = 6 × 3.7 = 22.2 V

## 3. Battery Energy

Battery energy is estimated using nominal voltage and battery capacity.

E = V × C

Where:

- E = Battery energy (Wh)
- V = Nominal battery voltage (V)
- C = Battery capacity (Ah)

Battery capacity conversion:

C (Ah) = Capacity (mAh) / 1000

Example:

For a 22.2 V, 10,000 mAh battery:

E = 22.2 × 10 = 222 Wh

## 4. Usable Battery Energy

Not all nominal battery energy is assumed to be available during flight.

Usable energy is estimated using a user-defined usable fraction.

E_usable = E × f

Where:

- E_usable = Usable energy (Wh)
- E = Nominal battery energy (Wh)
- f = Usable battery fraction (0 to 1)

Example:

For an assumed usable fraction of 0.8:

E_usable = 222 × 0.8 = 177.6 Wh

The usable fraction is an input assumption and must be selected according to battery and operational requirements.

## 5. Electrical Power

Electrical power is calculated using voltage and current.

P = V × I

Where:

- P = Electrical power (W)
- V = Voltage (V)
- I = Average total current (A)

Example:

P = 22.2 × 30 = 666 W

## 6. Theoretical Flight Endurance

Theoretical endurance is estimated by dividing usable battery energy by average electrical power.

T = (E_usable / P) × 60

Where:

- T = Endurance (minutes)
- E_usable = Usable battery energy (Wh)
- P = Average electrical power (W)

Example:

T = (177.6 / 666) × 60

T = 16 minutes

This calculation assumes constant average power and does not model changing flight conditions.

## 7. Hover Thrust

During hover, the total upward thrust must approximately balance aircraft weight.

Aircraft weight:

W = m × g

Required hover thrust per motor for an equally loaded multirotor:

T_motor = (m × g) / N_motors

Where:

- T_motor = Required hover thrust per motor (N)
- m = Aircraft mass (kg)
- g = Gravitational acceleration (9.80665 m/s²)
- N_motors = Number of motors

Example:

For a 2.5 kg quadcopter:

T_motor = (2.5 × 9.80665) / 4

T_motor = 6.13 N

## 8. Thrust-to-Weight Ratio

Thrust-to-weight ratio indicates the relationship between maximum available thrust and aircraft weight.

TWR = T_max / W

Where:

- TWR = Thrust-to-weight ratio
- T_max = Maximum total thrust (N)
- W = Aircraft weight (N)

Example:

TWR = 60 / (2.5 × 9.80665)

TWR ≈ 2.45

## 9. Engineering Assumptions

The current model uses the following assumptions:

- Battery nominal cell voltage is 3.7 V.
- Battery energy is estimated using nominal voltage.
- Average total current is treated as constant.
- Usable battery fraction is supplied by the user.
- Motor thrust is assumed to be equally distributed during hover.
- Maximum total thrust is treated as a supplied input.
- Gravitational acceleration is assumed to be 9.80665 m/s².

## 10. Model Limitations

The current model does not explicitly simulate:

- Battery voltage sag under load.
- Battery ageing and temperature effects.
- Motor and propeller efficiency.
- ESC electrical losses.
- Aerodynamic drag.
- Wind and atmospheric conditions.
- Changing current consumption during flight.
- Transient manoeuvres and payload effects.

Therefore, calculated endurance and thrust values are preliminary estimates, not validated flight performance.

## 11. Future Development

Potential improvements include:

- Battery discharge and voltage-sag modelling.
- Motor and propeller performance maps.
- Altitude and air-density corrections.
- Flight-log-based endurance validation.
- Comparison of multiple UAV configurations.
