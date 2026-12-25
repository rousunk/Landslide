"""Landslide alert - Raspberry Pi + LiDAR (Stage 2)
Reads distance from LiDAR, alerts driver, logs emergency alert.
Simulation mode included for testing without hardware.
"""
import time

ALERT_DISTANCE_M = 30.0
DANGER_DISTANCE_M = 10.0

def classify(distance_m):
    if distance_m is None:
        return "NO_READING"
    if distance_m <= DANGER_DISTANCE_M:
        return "DANGER"
    if distance_m <= ALERT_DISTANCE_M:
        return "ALERT"
    return "SAFE"

def alert_driver(status, distance_m):
    if status == "DANGER":
        print(f"DANGER: object at {distance_m:.1f} m - buzzer ON, red LED, brake warning")
        print("Emergency alert ready: 112 / 108 with location")
    elif status == "ALERT":
        print(f"ALERT: object at {distance_m:.1f} m - buzzer beep, yellow LED")
    elif status == "SAFE":
        print(f"SAFE: {distance_m:.1f} m")
    else:
        print("No LiDAR reading")

def simulate():
    for d in [45, 32, 28, 18, 9, 25, 50]:
        alert_driver(classify(d), d)
        time.sleep(0.2)

if __name__ == "__main__":
    simulate()
