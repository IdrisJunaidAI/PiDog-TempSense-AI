# PiDog HAT+ 5 and GY906 / MLX90614 wiring gate

**DO NOT POWER THE CIRCUIT UNTIL ALL GATES PASS.**

## Observed hardware

- Existing SunFounder Robot HAT+ 5 and 6 DOF IMU.
- Spare IMU J2 appears accessible with markings GND, 3V3, SDA, SCL.
- Purchased Teyleten GY906 breakout has VIN, GND, SCL, SDA labels.
- Supplied four pin sensor header is unsoldered.

## Electrical map (signals, NOT physical order)

| PiDog I2C | GY906 breakout |
| --- | --- |
| GND | GND |
| SCL | SCL |
| SDA | SDA |
| Verified supply | VIN |

**Important:** Breakout voltage and I2C pull-up voltage must be established from the exact board specification or bench measurements.
The GY906 VIN marking is not proof it accepts 3.3 V. Never apply 5 V to Pi 3.3 V GPIO.
The IMU connector and GY906 pin order differ. Check each conductor with continuity mode.

## Safe assembly

1. Shut down PiDog and physically disconnect robot and external power.
2. Solder the four-pin header or use a professionally terminated connector. Check for shorts.
3. Identify IMU J2 orientation, verify connector size, measure each cable conductor end-to-end.
4. Verify supply, I2C pull-ups, sensor default address and shared bus load.
5. Secure cable away from every servo joint, body and head travel.
6. Power on. Run `sudo i2cdetect -y 1` without disconnecting existing IMU.
7. If 0x5A does not appear or existing devices disappear, power down and inspect.

## Mounting

Keep sensor field of view clear and thermally isolated from Pi/Robo HAT heat.
Do not assume an ultrasonic sensor reading equals the sensor-to-forehead distance.
The robot remains stationary for readings in the baseline implementation.
