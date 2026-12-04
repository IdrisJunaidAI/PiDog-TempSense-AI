# Create and publish the project repository

These commands assume you have downloaded and extracted the project archive.

1. On GitHub, create a **new empty** repository named `PiDog-TempSense-AI` under `IdrisJunaidAI`. Do not generate GitHub README, license, or gitignore because this project already contains them.
2. On your computer, from the extracted project root:

```bash
git init
git branch -M main
git add .
git commit -m "feat: initial PiDog infrared sensing prototype"
git remote add origin https://github.com/IdrisJunaidAI/PiDog-TempSense-AI.git
git push -u origin main
```

3. Under repository Settings, add description `Educational PiDog infrared surface temperature monitoring, validation and safety controls` and topics `robotics`, `raspberry-pi`, `pidog`, `mlx90614`, `python`, `iot`, `sensor-fusion`.
4. Enable Issues, GitHub Actions, branch protections and required review checks if plan permits.
5. Add a **real hardware validation log** only after actual measured experiments. Never label simulated readings as measurements from a human.
6. Do not commit photos or identifying information from consenting participants.

## Suggested project board

Columns: Backlog, Ready, In progress, Verification, Done.

Initial issues: Electrical review; soldering and continuity; bus scan; real sensor readings; Robot HAT bus coexistence; fixed head mount; reference comparison; final report; 2–5 minute demonstration.
