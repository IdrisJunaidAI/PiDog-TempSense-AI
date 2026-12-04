# GY906 wiring guide: solder the loose four pin header FIRST

> **STOP BEFORE APPLYING POWER.** These instructions are for the Teyleten Robot GY906 / MLX90614 breakout shown in the project photographs and the SunFounder PiDog with Robot HAT+ 5 and 6 DOF IMU. The electrical connection is **proposed**, not physically tested on this exact robot.

![GY906 soldering orientation and PiDog I2C signal map](GY906_WIRING.svg)

## Photographic orientation references

The following are actual user supplied photos of the project's installed PiDog electronics and uninstalled GY906. They are **not** proof of correct wiring, electrical continuity, solder quality or successful temperature measurement.

![Robot HAT+ 5 visible in PiDog](../assets/photos/pidog_robot_hat_actual.jpg)

*Figure 1. Installed Robot HAT+ 5 and visible expansion area. Existing cables should remain connected.*

![SunFounder 6 DOF IMU and connectors](../assets/photos/pidog_imu_j2_actual.jpg)

*Figure 2. Existing 6 DOF IMU with an apparently available connector. Confirm the labels and J2 physical contact orientation on the real board before wiring.*

![Loose GY906 board and separate header](../assets/photos/gy906_sensor_header_actual.jpg)

*Figure 3. GY906 infrared sensor with unsoldered four pin header. Header assembly and electrical verification are pending.*

## 1. Why the header has unequal pin lengths

The supplied black four pin male header is **not defective**. The long exposed metal ends are intended to accept the female jumper sockets. The shorter ends normally pass through the four holes of the GY906 PCB and are soldered on the reverse side.

For a conventional assembly:

1. Turn OFF PiDog and disconnect all power. Work on the **loose GY906 board away from the robot**.
2. Identify the blue GY906 board holes labeled **VIN, GND, SCL, SDA**. Keep the board's labeled component side visible.
3. Insert the **shorter metal ends** of the four pin strip through the holes from the labeled component side. The black plastic spacer rests on or near that side. The **longer metal ends project outward**, making space for the female Dupont connectors.
4. Support the board level, turn it over carefully and **solder each of the four short ends on the underside**. Do not solder near PiDog's battery, camera, servo cables, or plastic chassis.
5. Inspect the joints: four separate solder fillets, no bridges, no loose connections, and no lifted pads. Never rely on an unsoldered friction fit.
6. If the header cannot be securely mounted in this orientation due to mechanical clearance, use a properly insulated wired connector professionally soldered to the GY906 pads instead. **Do not force the assembly.**

## 2. Wiring to the PiDog IMU spare connector

The existing IMU cable stays connected at **J1**. The spare **J2** is a proposed connection point on the same I2C bus; confirm available space and connector compatibility before use. The SunFounder IMU uses an **SH1.0 four contact connector**.

### Electrical signal mapping only

| Purchased GY906 breakout | PiDog IMU J2 bus signal | Condition |
| --- | --- | --- |
| `VIN` | `3V3` | **Only if the particular GY906 breakout is verified to operate correctly from 3.3 V** |
| `GND` | `GND` | Common ground |
| `SCL` | `SCL` | I2C clock |
| `SDA` | `SDA` | I2C data |

**WARNING: This table is not a physical left-to-right connector pinout.** The IMU board has reversed label arrangements at opposite connectors, and cable wire colors are not standardized. Map every contact using the printed silkscreen and a multimeter continuity test. Do not assume that attaching four adjoining female connectors in their packaging order produces the correct mapping.

Some GY906 boards include regulators and pullups; others differ. **A voltage regulator observed on the back is not proof of safe 3.3 V VIN operation or safe SDA/SCL pullup levels.** Verify exact specifications and power and signal voltages before connection. Never feed 5 V into PiDog's 3.3 V bus.

## 3. Power-off electrical safety checklist

- [ ] Soldered header is mechanically secure, with no shorts between adjacent contacts.
- [ ] Actual connector fits J2 freely, without force or exposed loose contacts.
- [ ] Exact cable conductor-to-contact continuity documented for all four signals.
- [ ] Sensor supply voltage and I2C pullup levels verified for this breakout.
- [ ] All power disconnected while making or changing electrical connections.
- [ ] Existing IMU and other PiDog wiring left intact.
- [ ] New wiring secured away from moving head and servo mechanisms.

## 4. First power-on check

Before installing the sensor, record existing I2C addresses:

```bash
sudo i2cdetect -y 1
```

After connecting a **verified and correctly wired** sensor, scan again:

```bash
sudo i2cdetect -y 1
```

The default MLX90614 address is typically `0x5A`. Existing devices should remain visible. If the sensor fails to appear or existing devices disappear, **power off**, inspect wiring, and do not continue to motor control.

## 5. Mechanical mounting

Mount the sensor on an insulated, secured bracket near the head. Keep the optical opening clear, route wiring with controlled slack, avoid motor and processor heat, and perform initial readings with PiDog stationary.

## Reference documents

- [SunFounder PiDog 6 DOF IMU](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_6dof_imu.html)
- [SunFounder PiDog documentation](https://docs.sunfounder.com/projects/pidog/en/latest/)
- [Melexis MLX90614 product information](https://www.melexis.com/en/product/mlx90614/digital-plug-play-infrared-thermometer-to-can)
