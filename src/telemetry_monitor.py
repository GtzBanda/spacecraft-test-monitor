def check_temperature(temperature):
    if temperature <= 80:
        return "NORMAL"
    elif temperature <= 90:
        return "WARNING"
    else:
        return "CRITICAL"


def check_battery(battery):
    if battery >= 50:
        return "NORMAL"
    elif battery >= 20:
        return "WARNING"
    else:
        return "CRITICAL"


def check_voltage(voltage):
    if 24 <= voltage <= 32:
        return "NORMAL"
    elif 22 <= voltage < 24 or 32 < voltage <= 34:
        return "WARNING"
    else:
        return "CRITICAL"


def check_system_status(temperature, battery, voltage):
    temperature_status = check_temperature(temperature)
    battery_status = check_battery(battery)
    voltage_status = check_voltage(voltage)

    statuses = [temperature_status, battery_status, voltage_status]

    if "CRITICAL" in statuses:
        return "CRITICAL"
    elif "WARNING" in statuses:
        return "WARNING"
    else:
        return "NORMAL"


def calculate_trend(previous_value, current_value):
    if current_value > previous_value:
        return "INCREASING"
    elif current_value < previous_value:
        return "DECREASING"
    else:
        return "STABLE"

def detect_status_change(previous_status, current_status):
    if previous_status == current_status:
        return "NO CHANGE"
    else:
        return f"{previous_status} -> {current_status}"

def detect_status_change(previous_status, current_status):
    if previous_status == current_status:
        return "NO CHANGE"
    else:
        return f"{previous_status} -> {current_status}"