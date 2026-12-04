# Verification and validation plan

No real-world performance or clinical accuracy is claimed until independently measured.

| Test | Condition | Acceptance / evidence |
| --- | --- | --- |
| TS01 | I2C connection | `i2cdetect -y 1` shows expected address, other PiDog devices remain available |
| TS02 | Sensor read | Ambient and object data are received without bus errors |
| TS03 | Repeatability | Run 10 samples for multiple distances; report spread and actual measurements |
| TS04 | Stability failure | Artificial or actual unstable readings return REPEAT |
| TS05 | Close obstacle | Unsafe proximity blocks acquisition |
| TS06 | Device disconnect | ERROR status, no fabricated number |
| TS07 | Software stop | Stop prevents new measurement; hardware motion checked separately |
| TS08 | Dashboard | Current state, timestamps, measured values accurate |
| TS09 | Reference comparison | Report individual errors and MAE with matched reference setup |

Collect results in local private files; anonymize any evidence intended for GitHub.
Human forehead and core temperature are not interchangeable.
