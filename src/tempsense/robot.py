"""Conservative PiDog adapter: no locomotion, no automatic human approach."""


class SimulatedRobot:
    def distance_cm(self) -> float:
        return 45.0

    def stop(self) -> None:
        pass

    def close(self) -> None:
        pass


class RealPidog:
    """Uses SunFounder APIs; robot remains stationary during measurement."""
    def __init__(self):
        from pidog import Pidog
        self.dog = Pidog()
        self.stop()

    def distance_cm(self) -> float:
        return float(self.dog.ultrasonic.read_distance())

    def stop(self) -> None:
        self.dog.body_stop()
        self.dog.head_stop()
        self.dog.tail_stop()

    def close(self) -> None:
        try:
            self.stop()
        finally:
            self.dog.close()
