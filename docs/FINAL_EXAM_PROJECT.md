# ITAI 2374 Final Examination Package

## Course and project

**Course:** ITAI 2374 Robotics Systems and Applications  
**Module:** 15 and 16, Final Project Work & Presentation  
**Project:** PiDog TempSense AI  
**Institution:** Houston Community College  
**Maintainer:** Idris Junaid  
**Team contributors:** Armani Roblero Mejia, Idris Junaid, Ibrahim and Esbeide, as identified in the team portfolio.

## Professor deliverable checklist

| Required submission | Instructor specification | Package status |
| --- | --- | --- |
| GitHub repository | Clean version-controlled source | [Existing repository](https://github.com/IdrisJunaidAI/PiDog-TempSense-AI) |
| Technical report | 4 to 6 pages | 5-page MLA-formatted report prepared as DOCX and PDF outside GitHub |
| Demonstration video | 2 to 5 minutes, actual system | Shot list and narration prepared; **real recording not completed by this documentation update** |
| Presentation | 10 to 12 slides, 10 to 12 min team presentation | 12-slide PPTX with presenter notes and PDF prepared outside GitHub |
| Ethical reflection | 1/2 to 1 page, accompanying report | 1-page reflection prepared as DOCX and PDF |

The completed Word, PowerPoint, and PDF artifacts are downloadable in the corresponding ChatGPT delivery. **They are not committed to this repository unless uploaded separately.**

## Evidence supported by the current record

The owner supplied a terminal photograph showing:

* Direct I2C read at `0x5A` register `0x07`, returning `0x399a`.
* Under the standard MLX90614 object temperature register conversion, approximately **21.77°C**.
* A Python temperature logging script printing values in Celsius and Fahrenheit.
* 21 visible observations between **21.79°C** and **27.79°C**, reproduced as a transparent transcription in [experimental evidence](EXPERIMENTAL_TEMPERATURE_EVIDENCE.md).

This establishes a meaningful infrared sensing milestone, but **does not validate core body temperature, clinical diagnosis, response time, reference thermometer accuracy, or a single combined face tracking and temperature sensing application**.

## Technical design

PiDog hardware and camera are the established robotics base. The sensor integration adds the GY906 MLX90614 IR thermopile through I2C, with a stationary sensing protocol, sensor data validation, local status display, and manual override.

A final integrated demonstration should show a consenting participant approaching, optional camera interaction, a controlled stationary infrared reading, real sensor output with timestamp, and a safe reset or stop. Record those steps only if the integrated code truly performs them.

## Scientific and ethical limitations

* MLX90614 output is a **surface temperature estimate within its field of view**.
* The electrical configuration of the specific GY906 breakout, solder joints, and shared I2C bus must pass hardware inspection.
* Do not diagnose fever or treat forehead readings as calibrated core body temperatures.
* Avoid storing faces and identifiable data without consent.
* Keep an independent operator ability to stop physical motion.

## Rubric mapping

The instructor weights Technical Implementation 30%, Innovation and Design 25%, Integration Quality 20%, Documentation and Presentation 15%, and Ethical Awareness 10%. These categories must be evaluated against actual demonstration evidence, not promised functions.

## Source and team credit

* [Original module presentation](https://docs.sunfounder.com/projects/pidog/en/latest/) is the course-specific assignment provided by the instructor. (Instructor presentation was uploaded directly to the course project.)
* [SunFounder PiDog docs](https://docs.sunfounder.com/projects/pidog/en/latest/)
* [Melexis MLX90614 product and datasheet](https://www.melexis.com/en/product/MLX90614/Digital-Plug-and-Play-Infrared-Thermometer-TO-Can)
* [Armani Roblero Robotics Portfolio](https://github.com/aarm3-bit/Armani-Roblero-Robotics-Portfolio)
* [Shared temperature experiment videos](https://drive.google.com/drive/folders/16Y5A9btu2KNmkTWei4IUS7WjdrwOYUC8)

## Maintainer

[LinkedIn: Connect with Idris Junaid](https://www.linkedin.com/in/idris-junaid-045b1b1bb/)  
[School email: idris.junaid@hccs.edu](mailto:idris.junaid@hccs.edu)
