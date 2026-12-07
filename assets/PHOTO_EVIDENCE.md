# Original photograph evidence register

This project intentionally uses **original student supplied PiDog photographs** rather than generic product photography. The images document hardware appearance and assembly configuration, not proof of electrical performance.

## Photographs already in this repository

| Filename | Origin | Documented observation | Limitation |
| --- | --- | --- | --- |
| [pidog_robot_hat_actual.jpg](photos/pidog_robot_hat_actual.jpg) | User supplied PiDog hardware photo, November 2026 | Robot HAT+ 5 and cable routing | Does not establish pin continuity |
| [pidog_imu_j2_actual.jpg](photos/pidog_imu_j2_actual.jpg) | User supplied PiDog hardware photo, November 2026 | 6 DOF IMU with existing and apparently free connectors | J2 electrical mapping requires verification |
| [gy906_sensor_header_actual.jpg](photos/gy906_sensor_header_actual.jpg) | User supplied purchased materials photo, December 2026 | GY906 sensor and **separate unsoldered header** | Does not establish a functioning sensor |

These embedded photographs are lightweight preview copies. The original photographs remain separate from the code and should be preserved in the course's evidence archive.

## Additional original photographs prepared for upload

The owner supplied the following additional project photos, available in the accompanying photo asset package:

| Filename | Appropriate location |
| --- | --- |
| `pidog_cable_routing_actual.jpg` | Cable clearance and installation notes |
| `gy906_module_back_actual.jpg` | GY906 module identification and voltage verification notes |
| `gy906_materials_actual.jpg` | Materials inventory and procurement evidence |

Additional Lab 2 assembly photos were identified in the earlier course report as `IMG_3215.jpeg` through `IMG_3225.jpeg`, but the standalone original files could not be retrieved. They are **not** silently replaced with invented or third party photographs.

## Lab 8 evidence sheet and historical robotics demonstrations

The original Team 3 Lab 8 composite image contains grouped photographs of PiDog's wake up, patrol, response and rest, face tracking, push up, howling and balance, keyboard control, and ball tracking exercises.

**Status:** Original screenshot received in project conversation; not yet uploaded to GitHub. The exact image is packaged for manual upload as `assets/photos/lab08_team3_evidence.webp`. Its presence will support the earlier coursework, but it must not be labeled as a completed TempSense sensor experiment.

## Temperature acquisition evidence, December 2026

A terminal screenshot shared by the project owner shows a Raspberry Pi `i2cget` word response of `0x399a` at device `0x5A`, object register `0x07`, followed by repeated Celsius and Fahrenheit measurements from `temperature_test.py`.

- [Figure recreated from values visible in the screenshot](../assets/temperature_measurement_transcription.svg)
- [Measurement provenance, raw transcription and limitations](../docs/EXPERIMENTAL_TEMPERATURE_EVIDENCE.md)
- [Team video evidence folder](https://drive.google.com/drive/folders/16Y5A9btu2KNmkTWei4IUS7WjdrwOYUC8)

**Source fidelity:** The SVG is a chart reconstructed from observed terminal values, not the original uploaded photograph. The actual terminal screenshot has not been committed as a binary image; redact private network addresses and unrelated screen content before uploading the original, then place it at `assets/photos/temperature_terminal_original.webp`.

## Rules for future evidence

1. Record the source lab and date when known. Do not guess missing timestamps.
2. Explain exactly what is visible; do not claim verification that a still image cannot demonstrate.
3. Avoid recording faces, credentials, sensitive network addresses or private information.
4. Keep simulated plots and real hardware photographs clearly separated.
5. Preserve full resolution originals locally and commit suitable compressed copies for GitHub.

