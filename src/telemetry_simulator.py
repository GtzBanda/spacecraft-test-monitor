import random
import time
from datetime import datetime

from src.telemetry_monitor import (
    check_system_status,
    calculate_trend,
    detect_status_change
)


def generate_temperature():
    return round(random.uniform(60, 95), 1)


def generate_battery():
    return round(random.uniform(10, 100), 1)


def generate_voltage():
    return round(random.uniform(20, 35), 1)


def generate_telemetry():
    temperature = generate_temperature()
    battery = generate_battery()
    voltage = generate_voltage()

    return {
        "temperature": temperature,
        "battery": battery,
        "voltage": voltage
    }


def process_telemetry(telemetry, previous_telemetry=None, previous_status=None):
    temperature = telemetry["temperature"]
    battery = telemetry["battery"]
    voltage = telemetry["voltage"]

    overall_status = check_system_status(
        temperature,
        battery,
        voltage
    )

    result = {
        "telemetry": telemetry,
        "overall_status": overall_status
    }

    if previous_telemetry is not None:
        result["temperature_trend"] = calculate_trend(
            previous_telemetry["temperature"],
            temperature
        )

        result["battery_trend"] = calculate_trend(
            previous_telemetry["battery"],
            battery
        )

        result["voltage_trend"] = calculate_trend(
            previous_telemetry["voltage"],
            voltage
        )

    if previous_status is not None:
        result["status_change"] = detect_status_change(
            previous_status,
            overall_status
        )
    else:
        result["status_change"] = "INITIAL STATUS"

    return result


def run_simulator():
    telemetry_history = []
    previous_telemetry = None
    previous_status = None

    while True:
        telemetry = generate_telemetry()
        telemetry["timestamp"] = datetime.now().strftime("%H:%M:%S")

        telemetry_history.append(telemetry)

        temperature = telemetry["temperature"]
        battery = telemetry["battery"]
        voltage = telemetry["voltage"]

        if previous_telemetry is not None:
            temperature_trend = calculate_trend(
                previous_telemetry["temperature"],
                temperature
            )

            battery_trend = calculate_trend(
                previous_telemetry["battery"],
                battery
            )

            voltage_trend = calculate_trend(
                previous_telemetry["voltage"],
                voltage
            )

        overall_status = check_system_status(
            temperature,
            battery,
            voltage
        )

        if previous_status is not None:
            status_change = detect_status_change(
                previous_status,
                overall_status
            )
        else:
            status_change = "INITIAL STATUS"

        print(f"Time: {telemetry['timestamp']}")
        print(f"Temperature: {temperature} °C")
        print(f"Battery: {battery} %")
        print(f"Voltage: {voltage} V")

        if previous_telemetry is not None:
            print(f"Temperature Trend: {temperature_trend}")
            print(f"Battery Trend: {battery_trend}")
            print(f"Voltage Trend: {voltage_trend}")

        print(f"Overall Status: {overall_status}")
        print(f"Status Change: {status_change}")
        print("------------------------------")

        previous_telemetry = telemetry
        previous_status = overall_status

        time.sleep(2)


if __name__ == "__main__":
    run_simulator()