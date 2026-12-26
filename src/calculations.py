
GRAVITY = 9.80665


def calculate_battery_voltage(cells, cell_voltage=3.7):
    """Calculate nominal battery voltage."""
    return cells * cell_voltage


def calculate_battery_energy(voltage, capacity_mah):
    """Calculate battery energy in watt-hours."""
    capacity_ah = capacity_mah / 1000
    return voltage * capacity_ah


def calculate_usable_energy(energy_wh, usable_fraction):
    """Calculate usable battery energy."""
    return energy_wh * usable_fraction


def calculate_power(voltage, current):
    """Calculate electrical power in watts."""
    return voltage * current


def calculate_endurance(usable_energy_wh, power_w):
    """Estimate theoretical endurance in minutes."""
    if power_w <= 0:
        raise ValueError("Power must be greater than zero.")

    return (usable_energy_wh / power_w) * 60


def calculate_hover_thrust(mass_kg, motor_count):
    """Calculate required hover thrust per motor in newtons."""
    if motor_count <= 0:
        raise ValueError("Motor count must be greater than zero.")

    weight_n = mass_kg * GRAVITY
    return weight_n / motor_count


def calculate_thrust_to_weight(mass_kg, max_total_thrust_n):
    """Calculate thrust-to-weight ratio."""
    if mass_kg <= 0:
        raise ValueError("Mass must be greater than zero.")

    weight_n = mass_kg * GRAVITY
    return max_total_thrust_n / weight_n
