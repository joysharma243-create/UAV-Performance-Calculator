
from src.calculations import (
    calculate_battery_voltage,
    calculate_battery_energy,
    calculate_usable_energy,
    calculate_power,
    calculate_endurance,
    calculate_hover_thrust,
    calculate_thrust_to_weight,
)


def main():
    print("\n===== UAV PERFORMANCE CALCULATOR =====\n")

    try:
        mass = float(input("Enter AUW (kg): "))
        motors = int(input("Enter number of motors: "))
        cells = int(input("Enter battery cell count (S): "))
        capacity = float(input("Enter battery capacity (mAh): "))
        current = float(input("Enter average total current (A): "))
        usable_fraction = float(input("Enter usable battery fraction (e.g. 0.8): "))
        max_thrust = float(input("Enter maximum total thrust (N): "))

        if mass <= 0 or motors <= 0 or cells <= 0 or capacity <= 0:
            raise ValueError("Mass, motors, cells and capacity must be positive.")

        if current <= 0 or max_thrust <= 0:
            raise ValueError("Current and maximum thrust must be positive.")

        if not 0 < usable_fraction <= 1:
            raise ValueError("Usable fraction must be greater than 0 and at most 1.")

        voltage = calculate_battery_voltage(cells)
        energy = calculate_battery_energy(voltage, capacity)
        usable_energy = calculate_usable_energy(energy, usable_fraction)
        power = calculate_power(voltage, current)
        endurance = calculate_endurance(usable_energy, power)
        hover_thrust = calculate_hover_thrust(mass, motors)
        twr = calculate_thrust_to_weight(mass, max_thrust)

        print("\n===== CALCULATION RESULTS =====")
        print(f"Nominal battery voltage: {voltage:.2f} V")
        print(f"Battery energy: {energy:.2f} Wh")
        print(f"Usable energy: {usable_energy:.2f} Wh")
        print(f"Electrical power: {power:.2f} W")
        print(f"Theoretical endurance: {endurance:.2f} minutes")
        print(f"Hover thrust per motor: {hover_thrust:.2f} N")
        print(f"Thrust-to-weight ratio: {twr:.2f}:1")

        print("\nNote: These are preliminary theoretical estimates,")
        print("not guaranteed flight performance.")

    except ValueError as error:
        print(f"\nInput error: {error}")


if __name__ == "__main__":
    main()
