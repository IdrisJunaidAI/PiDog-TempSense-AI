# PiDog TempSense AI

**A professionally structured educational contactless infrared surface temperature prototype for SunFounder PiDog V2 / Raspberry Pi 5 and the GY906 MLX90614 module.**

![Status](https://img.shields.io/badge/status-software%20prototype-blue) ![Python](https://img.shields.io/badge/python-3.10%2B-blue) ![Ethics](https://img.shields.io/badge/use-educational%20only-orange)

> **Safety and scope:** This project reports infrared **surface** temperature, not human core temperature. It is not a medical device and does not diagnose fever. The simulation is functional. Live PiDog / GY906 operations require the exact hardware wiring and runtime to be validated on the robot.

## Final project submission and presentation

The ITAI 2374 final examination requires a **4 to 6 page report**, a **10 to 12 slide presentation**, a **2 to 5 minute live-system demonstration video**, and a short ethical reflection. A five-page technical report, a twelve-slide presentation with speaker notes, a one-page ethical reflection and a demonstration storyboard have been prepared for the course submission. The actual demonstration recording and integrated robot validation are not claimed complete.

[View final examination delivery checklist and technical evidence](docs/FINAL_EXAM_PROJECT.md).

## Course project and team collaboration

**Houston Community College | ITAI 2374 Robotics Systems and Applications | Team 3**

This repository is Idris Junaid's maintained implementation and evidence portfolio for **PiDog TempSense AI**, an educational contactless infrared **surface temperature** monitoring prototype. It integrates the robotics platform built and exercised throughout the course with the additional GY906 / MLX90614 infrared sensing workflow.

The contactless temperature project was developed collaboratively by **Armani Roblero Mejia, Idris Junaid, Ibrahim and Esbeide**, as documented in the [original team repository](https://github.com/aarm3-bit/Armani-Roblero-Robotics-Portfolio). Earlier PiDog labs are shared course background; this repository separately tracks implementation and verification of TempSense features.

[Team development portfolio](https://github.com/aarm3-bit/Armani-Roblero-Robotics-Portfolio) · [Collaboration and attribution](docs/TEAM_COLLABORATION.md) · [Team experiment videos on Google Drive](https://drive.google.com/drive/folders/16Y5A9btu2KNmkTWei4IUS7WjdrwOYUC8)

## Live temperature sensor evidence

A recent terminal capture shows **a successful direct I²C word read from sensor address `0x5A`, register `0x07`**, returning `0x399a`. For the standard MLX90614 object register conversion this corresponds to approximately **21.77°C**. The accompanying Python terminal output displays changing temperature values in Celsius and Fahrenheit, including values around **21.79°C through 27.79°C**.

This is meaningful evidence of infrared sensor communication and data acquisition even though an earlier `i2cdetect` scan did not show `0x5A`. It is **not** evidence of calibrated body temperature accuracy, simultaneous face tracking, or autonomous PiDog sensing.

![Temperature readings transcribed from supplied terminal evidence](assets/temperature_measurement_transcription.svg)

*Figure: Engineering visualization transcribed from the supplied terminal screenshot. Not an original screenshot, full raw data log, or clinical validation.*

[Read experimental evidence and calculations](docs/EXPERIMENTAL_TEMPERATURE_EVIDENCE.md) · [Watch ice water temperature test](https://drive.google.com/file/d/1vWDIUuGVGOwy5Y_-IUNZt9GbPevOsZxU/view?usp=drivesdk) · [Watch second team experiment](https://drive.google.com/file/d/1tHU19R8QLUXmfmLrgxMEoRftsMpUE3f5/view?usp=drivesdk)

## PiDog in action: original ITAI 2374 photographs

These are **actual photographs of the robot used in the course**, not stock images or renders. They document PiDog's existing mechanical and electronics platform as captured during earlier course activities; the sensor was subsequently soldered and tested separately.

![Actual PiDog assembled in the robotics laboratory](assets/photos/pidog_side_view_lab_actual.jpg)

*Figure 1. Actual PiDog side profile showing the chassis, leg servos, cable routing and raised head.*

| Actual Robot HAT+ 5 | Existing 6 DOF IMU | Purchased GY906 |
| :---: | :---: | :---: |
| ![Actual Robot HAT photo](assets/photos/pidog_robot_hat_actual.jpg) | ![Actual IMU connection photo](assets/photos/pidog_imu_j2_actual.jpg) | ![Actual GY906 breakout and unsoldered header](assets/photos/gy906_sensor_header_actual.jpg) |
| Current expansion hardware | I2C shared bus candidate | Earlier photo shows **unsoldered sensor**, not its current state |

The [evidence register](assets/PHOTO_EVIDENCE.md) explains what these photographs support. Previous face tracking and motion work belongs to Lab 8; the sensor has now produced terminal readings, while complete autonomous human temperature detection remains unverified.

## ITAI 2374 Team 3 Lab 8: Actual PiDog demonstrations

The original Lab 8 evidence sheet supplied by the project owner documents **12 numbered exercises** represented in grouped panels, including the following visible demonstrations:

| Lab 8 exercise | What the photographs show | Relationship to TempSense AI |
| --- | --- | --- |
| Project 1: Wake Up | Resting and standing PiDog poses | Startup and safe positioning |
| Projects 3–4: Patrol | Movement and overhead robot view | Existing motion capability and future supervised positioning |
| Projects 5–6: Response / Rest / Be Picked Up | LED response and hand interaction | Existing interaction behaviors |
| Project 7: Face Track | PiDog tracking a person | Relevant precursor to human alignment; **not yet integrated into TempSense AI** |
| Project 8: Push Up | Lowered and raised robot poses | Demonstrates programmed joint actions |
| Projects 9–10: Howling / Balance | Sound and stable posture | Voice/audio and stationary sensing context |
| Project 11: Play PiDog with Keyboard | Interactive robot control | Operator control and safety concepts |
| Project 13: Ball Track | Ball in view and tracking | Vision tracking evidence, not human temperature detection |

**Evidence status:** These images are evidence of earlier ITAI 2374 Lab 8 exercises only. They are **not proof that the GY906 is wired, soldered, detected by I2C, or measuring temperature**.

The complete Lab 8 composite sheet is archived as historical coursework evidence; the current repository displays representative genuine PiDog platform photographs above.

## First hardware operation: solder and wire the GY906

**Historical installation instruction:** The supplied 4-pin header arrived loose and was subsequently soldered to the GY906. Verify actual solder quality and cable continuity before modifying connections. The label order on the GY906 is `VIN GND SCL SDA`.

![GY906 sensor header orientation and proposed PiDog wiring](hardware/GY906_WIRING.svg)

**Current electrical status:** A user-supplied terminal screenshot supports actual GY906 register communication. Supply compatibility, connector security, and stable operation alongside all PiDog subsystems still require documented verification. Keep the existing IMU connection intact.

Read the full [soldering and wiring procedure](hardware/WIRING.md) before attempting hardware installation.

## Features

- Reproducible deterministic **simulation mode** with no hardware dependencies.
- A modular, I2C based GY906/MLX90614 temperature driver.
- Ten-sample acquisition with median, variation checks and explicit REPEAT status.
- Conservative PiDog adapter reusing SunFounder API for ultrasonic proximity and software stop.
- No autonomous locomotion or automatic approach. Robot remains stationary for acquisition.
- Optional **localhost-only** Flask dashboard with measure, stop, reset, status.
- Automated tests and GitHub Actions CI.
- An electrical wiring gate and verification checklist.
- No facial recognition, personal photographs, cloud logging or clinical interpretation.

## Quick start on laptop (safe simulation)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[web,test]'
python -m pytest -q
tempsense --mode sim
tempsense --mode sim --web
```

Open `http://127.0.0.1:5050`. The dashboard exposes controls **only on localhost**, intentionally not over the network.

Windows PowerShell: `.venv\Scripts\Activate.ps1` instead of `source .venv/bin/activate`.

## Raspberry Pi 5 sensor bench test

1. Read [hardware/WIRING.md](hardware/WIRING.md) first. Solder the header and verify the exact module supply and I2C levels.
2. Do not unplug the existing IMU. Do not disturb the Robot HAT servo connections.
3. Confirm base PiDog works and check baseline bus addresses before making changes.
4. On the Pi, inside a Python virtual environment:

```bash
sudo apt update
sudo apt install -y i2c-tools python3-venv
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
python -m pip install -e '.[hardware,web,test]'
sudo i2cdetect -y 1
python -m tempsense.cli --mode sensor
```

The sensor bench mode uses a *simulated* safe distance and **does not validate real-world target positioning**. The temperature, if read, comes from the hardware MLX90614. Clearly label this mixed bench mode when presenting evidence.

## Full stationary PiDog integration

Only after the sensor has passed I2C electrical, temperature, and compatibility checks:

```bash
# Confirm official SunFounder `pidog` package is available in the same Python environment.
python -c 'from pidog import Pidog; print("SunFounder import OK")'
python -m tempsense.cli --mode pidog
```

**Never install a second arbitrary package called `pidog` over a working SunFounder setup.** Follow the official installed examples and Python environment for your specific PiDog image.

On hardware, use a second authorized terminal or existing robot kill switch to interrupt power if a mechanical problem occurs. `--web` adds a dashboard but it cannot replace a physical stop.

## System architecture

```text
GY906 infrared thermopile ── I2C ─┐
                                   ├── Raspberry Pi 5 ── validation ── local dashboard
PiDog ultrasonic distance ────────┘           │
                                    official PiDog stationary stop interface
```

## CLI modes

| Mode | Temperature | Distance | Motors | Suitable for |
| --- | --- | --- | --- | --- |
| `sim` | simulated | simulated | simulated | tests, classroom demo of UI |
| `sensor` | real GY906 | simulated | none | isolated sensor bench test |
| `pidog` | real GY906 | real ultrasonic | sends stop commands, no locomotion | physical integration validation |

## Limitations and development roadmap

- Camera face detection, automatic alignment, TTS and ROS 2 are **future enhancements**. They are not claimed implemented here.
- Additional calibration, thermal drift, and IR field of view testing required.
- The baseline expects human target positioning in front of a stationary robot.
- The software stop is not a safety-rated emergency stop.
- The web server must remain on localhost unless authentication, authorization and physical safety controls are engineered and independently reviewed.

## Academic delivery

- [Verification and validation plan](docs/VALIDATION_PLAN.md)
- [Ethics and human interaction](docs/ETHICS.md)
- [Hardware wiring and installation](hardware/WIRING.md)
- [Experimental temperature evidence](docs/EXPERIMENTAL_TEMPERATURE_EVIDENCE.md)
- [Team contribution and source attribution](docs/TEAM_COLLABORATION.md)
- Code and simulation test evidence must be clearly separated from physical hardware results.

## References and attribution

- [SunFounder PiDog documentation](https://docs.sunfounder.com/projects/pidog/en/latest/)
- [SunFounder PiDog GitHub](https://github.com/sunfounder/pidog)
- [Adafruit MLX90614 Python implementation](https://github.com/adafruit/Adafruit_CircuitPython_MLX90614)
- [Existing temperature monitoring concept](https://github.com/IdrisJunaidAI/contactless-body-temperature-monitoring-using-raspberry-pi-)

Original integration code in this repository is independently authored for this project; third party SDKs and examples remain under their original licenses.

## Maintainer and contact

**Idris Junaid** | Houston Community College | ITAI 2374  
[![LinkedIn: Connect with Idris Junaid](https://img.shields.io/badge/LinkedIn-Connect%20with%20Idris%20Junaid-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/idris-junaid-045b1b1bb/)  
[![School email: idris.junaid@hccs.edu](https://img.shields.io/badge/Email-idris.junaid%40hccs.edu-334155?logo=gmail&logoColor=white)](mailto:idris.junaid@hccs.edu)

**LinkedIn:** [Connect with Idris Junaid](https://www.linkedin.com/in/idris-junaid-045b1b1bb/)  
**School email:** [idris.junaid@hccs.edu](mailto:idris.junaid@hccs.edu)

## License

MIT. See [LICENSE](LICENSE).
