# Landslide Alerting System for Hilly Area Drivers

A vehicle-mounted warning system designed to detect falling rocks and landslide debris near a vehicle on hill roads and alert the driver as early as possible, so that the vehicle can be slowed or stopped before impact.

**Road Safety Hackathon 2027 — Theme 3: Emergency Care**

## Problem

On hill roads, rocks and landslide debris can fall onto a moving vehicle or its path with little or no warning. The driver may have almost no time to react. If a crash or rockfall impact then occurs on a remote stretch, help can also take a long time to arrive because there may be no witness nearby to raise the alarm.

This project addresses both parts of that problem:

1. **Early warning** — detect an obstacle or falling debris ahead of the vehicle and warn the driver.
2. **Emergency care** — if an impact still occurs, help raise an emergency alert promptly (see [Emergency alert](#emergency-alert) below).

## Demo and proof of concept

- **Demo video:** https://drive.google.com/file/d/1w2sMiukQxa-it02ARUrOWudBrJDGxeU7/view?usp=drivesdk
- **Wokwi crash/eCall simulation:** https://wokwi.com/projects/484455862680172545
- **Proof of concept (PoC):** https://drive.google.com/file/d/1cp2ul_6XD7z44XYkjrtSfrGhcQr_3ZgD/view?usp=drivesdk

## How it works

1. A distance sensor mounted on the vehicle scans the space ahead of it.
2. The controller continuously measures the distance to the nearest object in front of the sensor.
3. When an object comes within the danger distance, the controller triggers an alert.
4. The driver is warned so that the vehicle can be slowed or stopped before impact.

## Development so far

### Stage 1: Arduino + ultrasonic sensor (this repository)

The first prototype validates the basic detection-and-alert loop on low-cost, readily available hardware.

- **Controller:** Arduino Uno
- **Sensor:** HC-SR04 ultrasonic sensor (trigger pin 9, echo pin 10)
- **Alert:** LED on pin 13; measured distance printed to the Serial Monitor at 9600 baud
- **Logic:** the LED turns on when the measured distance is 23 cm or less, and off when it is greater
- **File:** `US_1_Raushan.ino`
- **Limitation:** the ultrasonic sensor's range is short, so at vehicle speed the warning time it can provide is very small. This is the main reason for the Stage 2 upgrade.

### Stage 2: Raspberry Pi + rotating LiDAR

The second stage moves the system towards something usable on a real vehicle.

- **Controller:** Raspberry Pi, for greater processing power, storage and network connectivity than the Arduino.
- **Sensor:** rotating LiDAR, for a much longer detection range — responsive up to about 30 m in testing — and coverage across the area ahead of the vehicle rather than a single narrow beam.
- **Sensor position:** mounted at the front of the vehicle, on the bonnet, so that a falling rock or debris ahead is detected as early as possible.
- **Alert:** screen, buzzer and LED, moving towards a dashboard-style interface that the Arduino could not support.

## Emergency alert

Under Theme 3 (Emergency Care), warning the driver is only part of the goal. If a rockfall impact or crash still happens, the system is designed to help summon assistance quickly, particularly where there may be no witness to make the call:

- **112** — national emergency number (police / integrated emergency response)
- **108** — ambulance / medical emergency service

Automatic emergency alerting to 112/108, with the vehicle's location, is a design goal for the connected (Raspberry Pi) stage. It is not implemented in the current Arduino sketch in this repository, and any live deployment would need to follow the applicable emergency-services and telecom requirements.

## Repository contents

| File | Description |
| --- | --- |
| `README.md` | This document |
| `US_1_Raushan.ino` | Stage 1 Arduino sketch: ultrasonic distance measurement and LED alert |

## Setup (Stage 1)

### Hardware required

- Arduino Uno (or compatible board)
- HC-SR04 ultrasonic sensor
- LED (the sketch also works with the board's built-in LED on pin 13)
- Jumper wires and a breadboard
- USB cable

### Wiring

| HC-SR04 / LED pin | Arduino pin |
| --- | --- |
| VCC | 5V |
| GND | GND |
| Trig | Digital pin 9 |
| Echo | Digital pin 10 |
| LED anode (via a suitable resistor, if using an external LED) | Digital pin 13 |
| LED cathode | GND |

### Steps

1. Connect the HC-SR04 and LED to the Arduino as shown in the wiring table above.
2. Install the [Arduino IDE](https://www.arduino.cc/en/software) if it is not already installed.
3. Clone or download this repository, then open `US_1_Raushan.ino` in the Arduino IDE.
4. Connect the Arduino to the computer with a USB cable.
5. In the Arduino IDE, select the correct board (**Tools → Board → Arduino Uno**) and port (**Tools → Port**).
6. Click **Upload** to flash the sketch to the board.
7. Open **Tools → Serial Monitor** and set the baud rate to **9600** to see the measured distance in centimetres.
8. Move an object towards the sensor: when it comes within 23 cm, the LED on pin 13 should light up; move it away and the LED should turn off.

> Test the prototype on the bench or in a controlled area first. Do not rely on it while driving.

## Roadmap

- AI/ML-based detection to identify rock and debris and ignore harmless objects.
- Automatic braking support when a rock is detected in the vehicle's path.
- Assisted vehicle movement forwards or backwards to move out of the falling-rock zone.
- Automatic emergency alerting to 112/108 with vehicle location after a detected impact.
- Field testing of detection range, false-alarm rate and alert timing at realistic vehicle speeds.

## Known limitations of the current sketch

The current Arduino sketch works as a bench prototype, but the following improvements have been identified and are still pending:

- The trigger pulse is 1000 microseconds; it should be 10 microseconds, with the trigger pin set LOW before the pulse so that the sensor is triggered cleanly.
- The delay between readings is only 10 ms; the ultrasonic sensor needs about 60 ms between readings for reliable measurements.
- `pulseIn` has no timeout, so the program can block if no echo is received; a timeout should be added and the no-echo case handled.
- There is no filtering of readings, so a single spurious measurement can switch the LED; averaging or median filtering should be added.
- The 23 cm threshold is suitable only for bench testing and is far too short for use on a moving vehicle.
- The sketch provides an LED alert only: there is no buzzer, display or emergency-alert function in the current code.

Note: These improvements are not included in the current sketch yet and must be included in the next iteration.

## Safety note

This is a hackathon prototype under development. It is not a certified safety system and must not be relied upon to prevent collisions or to summon emergency help. Drivers should always follow official road-safety guidance and local warnings for landslide-prone routes.

## Team

Developed by Raushan Kumar and team for the Road Safety Hackathon 2027, Theme 3: Emergency Care.
