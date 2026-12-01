from src.telemetry_monitor import (
    check_temperature,
    check_battery,
    check_voltage,
    check_system_status,
    calculate_trend,
    detect_status_change,
    detect_status_change
)


def test_temperature_normal():
    assert check_temperature(50) == "NORMAL"


def test_temperature_warning():
    assert check_temperature(85) == "WARNING"


def test_temperature_critical():
    assert check_temperature(95) == "CRITICAL"


def test_battery_normal():
    assert check_battery(90) == "NORMAL"


def test_battery_warning():
    assert check_battery(25) == "WARNING"


def test_battery_critical():
    assert check_battery(10) == "CRITICAL"


def test_voltage_normal():
    assert check_voltage(28.4) == "NORMAL"


def test_voltage_warning():
    assert check_voltage(33) == "WARNING"


def test_voltage_critical():
    assert check_voltage(20) == "CRITICAL"


def test_temperature_normal_upper_boundary():
    assert check_temperature(80) == "NORMAL"


def test_temperature_warning_lower_boundary():
    assert check_temperature(81) == "WARNING"


def test_temperature_warning_upper_boundary():
    assert check_temperature(90) == "WARNING"


def test_temperature_critical_lower_boundary():
    assert check_temperature(91) == "CRITICAL"


def test_battery_normal_lower_boundary():
    assert check_battery(50) == "NORMAL"


def test_battery_warning_upper_boundary():
    assert check_battery(49) == "WARNING"


def test_battery_warning_lower_boundary():
    assert check_battery(20) == "WARNING"


def test_battery_critical_upper_boundary():
    assert check_battery(19) == "CRITICAL"


def test_voltage_normal_lower_boundary():
    assert check_voltage(24) == "NORMAL"


def test_voltage_normal_upper_boundary():
    assert check_voltage(32) == "NORMAL"


def test_voltage_warning_lower_boundary():
    assert check_voltage(23.9) == "WARNING"


def test_voltage_warning_upper_boundary():
    assert check_voltage(32.1) == "WARNING"


def test_voltage_critical_lower_boundary():
    assert check_voltage(21.9) == "CRITICAL"


def test_voltage_critical_upper_boundary():
    assert check_voltage(34.1) == "CRITICAL"




def test_system_status_normal():
        assert check_system_status(70, 80, 28) == "NORMAL"

def test_system_status_warning():
        assert check_system_status(85, 80, 28) == "WARNING"

def test_system_status_critical():
        assert check_system_status(95, 80, 28) == "CRITICAL"

def test_system_status_critical_overrides_warning():
        assert check_system_status(85, 10, 28) == "CRITICAL"

def test_trend_increasing():
    assert calculate_trend(70, 75) == "INCREASING"


def test_trend_decreasing():
    assert calculate_trend(75, 70) == "DECREASING"


def test_trend_stable():
    assert calculate_trend(75, 75) == "STABLE"

def test_status_change_warning():
    assert detect_status_change("NORMAL", "WARNING") == "NORMAL -> WARNING"


def test_status_change_critical():
    assert detect_status_change("WARNING", "CRITICAL") == "WARNING -> CRITICAL"


def test_status_no_change():
    assert detect_status_change("NORMAL", "NORMAL") == "NO CHANGE"

def test_status_change_warning():
    assert detect_status_change("NORMAL", "WARNING") == "NORMAL -> WARNING"


def test_status_change_critical():
    assert detect_status_change("WARNING", "CRITICAL") == "WARNING -> CRITICAL"


def test_status_no_change():
    assert detect_status_change("NORMAL", "NORMAL") == "NO CHANGE"
