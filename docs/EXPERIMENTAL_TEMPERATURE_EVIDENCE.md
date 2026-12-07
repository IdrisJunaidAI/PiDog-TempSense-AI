# GY906 temperature measurement evidence and interpretation

## Evidence sources

1. Original screenshot supplied during ITAI 2374 final project testing, dated December 4, 2026 in the shown shell history.
2. Team Google Drive folder: https://drive.google.com/drive/folders/16Y5A9btu2KNmkTWei4IUS7WjdrwOYUC8
3. Videos listed in that folder, **Ice water temperature TEST** and **IMG_0803.MOV**. These file titles were verified; video frames and exact measurements from those videos have **not been independently analyzed**.
4. Team portfolio and project background: https://github.com/aarm3-bit/Armani-Roblero-Robotics-Portfolio

## Screen-observed technical evidence

The supplied terminal screenshot shows:

- I2C bus scan `sudo i2cdetect -y 1` lists existing PiDog addresses `0x15`, `0x36`, and `0x74`, but does not list `0x5A`.
- A subsequent direct command `sudo i2cget -y 1 0x5a 0x07 w` returns **`0x399a`**.
- A Python script `~/temperature_test.py` was executed in a virtual environment.
- The terminal displays repeated `Temperature:` values in Celsius and Fahrenheit that respond to changes in the observed target.
- The program concludes with `Temperature monitoring stopped.`

The direct I2C command is **strong evidence that a device responds at `0x5A`**, notwithstanding the blank address in the earlier scan. Different I2C probe commands can behave differently with SMBus compatible devices. For a standard MLX90614 object register, the raw word calculation gives:

```
Raw = 0x399a = 14746
Temperature in kelvin = 14746 × 0.02 = 294.92 K
Temperature in Celsius = 294.92 − 273.15 = 21.77 °C
```

This is consistent with readings near 21.8 °C displayed in the same screenshot, supporting functional IR sensor acquisition. The exact Python script is not present in this repository yet, so software provenance and sensor register configuration should be verified before claiming final integration.

## Temperature values transcribed from the screenshot

The following **21 readings** are transcribed from the visible console display; they are not an independently recovered raw data log and should not be presented as one.

```csv
sample,object_temperature_c
1,21.85
2,21.91
3,21.83
4,21.79
5,21.91
6,24.23
7,24.71
8,27.47
9,27.25
10,27.03
11,27.21
12,22.05
13,21.97
14,21.95
15,21.91
16,21.97
17,27.37
18,27.79
19,27.67
20,22.17
21,21.95
```

![Transcribed GY906 temperature measurement chart](../assets/temperature_measurement_transcription.svg)

## Findings, limitations, and acceptance status

| Verification item | Status |
| --- | --- |
| Raspberry Pi I2C bus operational | Observed |
| Direct response at device address `0x5A` | Observed from screenshot |
| Python program displays varying temperature readings | Observed from screenshot |
| Reference thermometer comparison | Not documented |
| Controlled distance and target emissivity | Not documented |
| Measurement uncertainty and repeatability acceptance | Not documented |
| Continuous PiDog IMU compatibility during temperature logging | Not documented |
| Face tracking plus real temperature measurement in one application | Not yet demonstrated in provided evidence |
| Clinical human fever detection or diagnosis | Not established and not claimed |

## Next experimental work

1. Preserve and commit the **original screenshot** as `assets/photos/temperature_terminal_original.webp` after checking for private information. The vector plot is a **reconstruction from displayed numbers**, not a copy of the screenshot.
2. Preserve `temperature_test.py` exactly as executed, or commit it with the original author's consent and credit. Do not substitute unverified source code.
3. Record ambient temperature, distance, target material, repeated readings, reference thermometer, lighting and test date.
4. Measure performance across controlled target conditions and document errors against a suitable reference.
5. Keep IR **surface** temperature separate from clinical body temperature interpretation.
