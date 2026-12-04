import pytest
from tempsense.core import Controller
from tempsense.robot import SimulatedRobot
from tempsense.simulator import SimulatedSensor

pytest.importorskip("flask")
from tempsense.web import create_app


def test_status_and_stop():
    app = create_app(Controller(SimulatedSensor(), SimulatedRobot(), sample_interval=0))
    client = app.test_client()
    assert client.get('/api/status').status_code == 200
    assert client.post('/api/stop').json['mode'] == 'STOPPED'
