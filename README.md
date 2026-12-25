# Landslide Alerting System for Hilly Area Drivers

A vehicle-mounted warning system that detects falling rocks and landslide debris near the vehicle and alerts the driver in time to react.

## Problem

On hill roads, rocks and debris can fall on a moving vehicle without warning. The driver gets almost no time to react, and if a crash happens in a remote stretch, help can take long to arrive because there may be no witness nearby.

## How it works

1. A distance sensor mounted on the vehicle scans the space around it.
2. When an object comes within the danger distance, the controller triggers an alert.
3. The driver is warned through LED and buzzer so the vehicle can be slowed or stopped before impact.

## Development so far

### Stage 1: Arduino + Ultrasonic (this repository)
- Controller: Arduino Uno
- Sensor: HC-SR04 ultrasonic sensor (trigger pin 9, echo pin 10)
- Alert: LED on pin 13, distance printed on Serial Monitor at 9600 baud
- Logic: LED turns ON when measured distance is 23 cm or less, OFF when greater
- File: `US_1_Raushan.ino`
- Limitation: ultrasonic range is short, so warning time is very small at vehicle speed.

### Stage 2: Raspberry Pi + LiDAR
- Controller upgraded to Raspberry Pi for more processing power, storage and network connectivity.
- Sensor upgraded to LiDAR for longer detection range (tested responsive up to about 30 m).
- Sensor position moved towards the front of the vehicle (bonnet side) so falling rock ahead is detected earlier.
- Alert through screen, buzzer and LED, moving towards a dashboard-style interface that Arduino could not support.

## Roadmap

- AI/ML based detection to identify rock/debris and ignore harmless objects.
- Automatic braking support when a rock is detected in the vehicle path.
- Assisted vehicle movement forward or backward to move out of the falling rock zone.
- Emergency alerting: if a crash or rockfall impact still happens, automatically alert police (112), ambulance (108) and emergency contacts with vehicle location.

## Repository contents

| File | Description |
|---|---|
| `US_1_Raushan.ino` | Arduino sketch for ultrasonic distance measurement and LED alert |

## Team

Developed by Raushan Kumar and team.

## Known limitations of the current sketch (to be fixed)

Note: the current Arduino sketch works, but the following improvements are identified and pending:

- Trigger pulse is 1000 microseconds; it should be 10 microseconds, with the trigger pin set LOW before the pulse.
- Delay between readings is only 10 ms; the ultrasonic sensor needs about 60 ms between readings for reliable measurement.
- `pulseIn` has no timeout, so the program can block if no echo is received; a timeout should be added.

These fixes are planned before the next prototype iteration.


Note: These improvements are not included in the current sketch yet and must be included in the next iteration.
