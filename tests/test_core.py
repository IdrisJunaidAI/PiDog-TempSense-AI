from tempsense.core import Controller
from tempsense.robot import SimulatedRobot
from tempsense.simulator import SimulatedSensor


class CloseRobot(SimulatedRobot):
    def distance_cm(self):
        return 10.0


def test_simulated_measurement():
    c = Controller(SimulatedSensor(), SimulatedRobot(), sample_interval=0)
    assert c.measure()["mode"] == "VALID_SURFACE_READING"


def test_proximity_rejects():
    c = Controller(SimulatedSensor(), CloseRobot(), sample_interval=0)
    assert c.measure()["mode"] == "REPEAT"


def test_stop_disables_measurement():
    c = Controller(SimulatedSensor(), SimulatedRobot(), sample_interval=0)
    c.stop()
    assert c.measure()["mode"] == "STOPPED"
    c.reset()
    assert c.measure()["mode"] == "VALID_SURFACE_READING"
