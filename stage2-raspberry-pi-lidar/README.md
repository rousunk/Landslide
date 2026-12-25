# Stage 2 - Raspberry Pi + LiDAR Landslide Alert

## Status
- Stage 1 Arduino ultrasonic prototype built and tested on model vehicle.
- Stage 2 Raspberry Pi + rotating LiDAR on bonnet, purchased and tested responsive up to about 30 m.
- Alert logic tested in simulation on 25 Dec 2026: SAFE, ALERT, DANGER classification verified.
- Emergency alert design ready: 112 police, 108 ambulance, emergency contacts with location on impact.

## How it works
1. LiDAR scans road ahead and slope side.
2. Distance 30 m or less: ALERT, buzzer beep, yellow warning.
3. Distance 10 m or less: DANGER, buzzer continuous, red warning, brake warning.
4. Impact detected: emergency alert with location.

## Files
- landslide_alert.py - Raspberry Pi Python code, simulation mode included.
- landslide_alert.ino - Improved Arduino sketch, 10 microsecond trigger, pulseIn timeout, 60 ms delay.

## Run simulation
python3 landslide_alert.py

Expected output: SAFE at 45 m, ALERT at 28 m, DANGER at 9 m.

## Connect Raspberry Pi
1. Connect LiDAR by USB/UART to Raspberry Pi.
2. Install Python 3.
3. Replace simulate() readings with LiDAR serial readings in landslide_alert.py.
4. Connect buzzer and LED to GPIO pins, test at low speed first.

## Proof / evidence
- Demo video: https://drive.google.com/file/d/1w2sMiukQxa-it02ARUrOWudBrJDGxeU7/view?usp=drivesdk
- PoC package: https://drive.google.com/file/d/1cp2ul_6XD7z44XYkjrtSfrGhcQr_3ZgD/view?usp=drivesdk
- Funded under UG Chanakya Fellowship Programme, iHub DivyaSampark, IIT Roorkee.
- Road Safety Hackathon 2027, Theme 3 Emergency Care.

## Honest limits
- 30 m at 40 km/h gives about 2.7 seconds reaction time.
- Automatic braking and AI/ML detection are roadmap, not yet built.
- This is a prototype, not a certified safety system.
