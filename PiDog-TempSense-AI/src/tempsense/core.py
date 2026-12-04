"""Synchronous measurement workflow with guarded proximity and stop flag."""
from dataclasses import asdict
from datetime import datetime, timezone
from threading import Event, Lock
from time import sleep
from .validation import validate


class Controller:
    def __init__(self, sensor, robot, *, min_clearance_cm=20.0, sample_count=10,
                 sample_interval=0.2, max_spread_c=0.5):
        self.sensor = sensor
        self.robot = robot
        self.min_clearance_cm = min_clearance_cm
        self.sample_count = sample_count
        self.sample_interval = sample_interval
        self.max_spread_c = max_spread_c
        self.stopped = Event()
        self.lock = Lock()
        self.measurement_lock = Lock()
        self.state = {"mode": "READY", "message": "Ready; educational surface readings only"}

    def snapshot(self):
        with self.lock:
            return dict(self.state)

    def _update(self, **kwargs):
        with self.lock:
            self.state = {**self.state, **kwargs}

    def stop(self):
        self.stopped.set()
        self.robot.stop()
        self._update(mode="STOPPED", message="Software stop requested")

    def reset(self):
        if self.measurement_lock.locked():
            return self.snapshot()
        self.robot.stop()
        self.stopped.clear()
        self._update(mode="READY", message="Ready for measurement", surface_c=None, ambient_c=None, spread_c=None, timestamp_utc=None)

    def measure(self):
        if not self.measurement_lock.acquire(blocking=False):
            return self.snapshot()
        try:
            return self._measure_locked()
        finally:
            self.measurement_lock.release()

    def _measure_locked(self):
        if self.stopped.is_set():
            return self.snapshot()
        self.robot.stop()
        self._update(mode="CHECKING", message="Checking clearance")
        try:
            distance = self.robot.distance_cm()
            if not self.min_clearance_cm <= distance <= 200:
                self._update(mode="REPEAT", message="Proximity outside test safety limits",
                             distance_cm=distance)
                return self.snapshot()
            self._update(mode="MEASURING", distance_cm=distance,
                         message="Stationary infrared acquisition")
            samples = []
            for _ in range(self.sample_count):
                if self.stopped.is_set():
                    return self.snapshot()
                samples.append(self.sensor.read())
                if self.sample_interval:
                    sleep(self.sample_interval)
            if self.stopped.is_set():
                return self.snapshot()
            reading = validate(samples, max_spread_c=self.max_spread_c)
            if self.stopped.is_set():
                return self.snapshot()
            self._update(mode=reading.status, **asdict(reading),
                         timestamp_utc=datetime.now(timezone.utc).isoformat(),
                         message=("Educational infrared surface reading only; not body core temperature"
                                  if reading.status == "VALID_SURFACE_READING" else reading.reason))
        except (OSError, ValueError, RuntimeError, AttributeError) as exc:
            self.robot.stop()
            if not self.stopped.is_set():
                self._update(mode="ERROR", message=f"Sensor or robot error: {type(exc).__name__}")
        return self.snapshot()
