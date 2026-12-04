# Professional release checklist

## Software verified

- [x] Python module compilation
- [x] Pure Python simulation output
- [x] Sensor decoder unit tests
- [x] Validation logic tests
- [x] Controller stop and proximity tests
- [ ] Flask integration tests in CI environment (not installed locally during generation)
- [ ] Built and installed distribution in clean environment

## Hardware pending

- [ ] GY906 header soldered
- [ ] Exact module supply and pull-up voltage verified
- [ ] IMU J2 cable contact mapping verified
- [ ] I2C address 0x5A and existing bus devices verified together
- [ ] Real object and ambient sensor readings
- [ ] Mechanical mounting and head travel clearance
- [ ] Robot HAT+ 5 SDK compatibility confirmed
- [ ] Reference sensor measurement comparison and results
- [ ] Full operator stop test and safe operator access

Do not call the project clinically validated or hardware qualified before these are complete.
