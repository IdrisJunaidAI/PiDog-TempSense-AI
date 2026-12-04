"""CLI entry point for simulation, real sensor testing and local dashboard."""
import argparse
import json
from .simulator import SimulatedSensor
from .robot import SimulatedRobot
from .core import Controller


def main(argv=None):
    parser = argparse.ArgumentParser(description="PiDog TempSense educational prototype")
    parser.add_argument("--mode", choices=("sim", "sensor", "pidog"), default="sim")
    parser.add_argument("--web", action="store_true", help="Bind dashboard to 127.0.0.1 only")
    parser.add_argument("--port", type=int, default=5050)
    parser.add_argument("--bus", type=int, default=1)
    parser.add_argument("--address", type=lambda v: int(v, 0), default=0x5A)
    args = parser.parse_args(argv)
    if args.mode == "sim":
        controller = Controller(SimulatedSensor(), SimulatedRobot(), sample_interval=0)
        controller._update(simulated=True)
        if args.web:
            from .web import serve
            serve(controller, args.port)
        else:
            print(json.dumps({"simulation": True, **controller.measure()}, indent=2))
        return
    from .sensor import LinuxSensor
    from .robot import RealPidog
    with LinuxSensor(args.bus, args.address) as sensor:
        robot = SimulatedRobot() if args.mode == "sensor" else RealPidog()
        # Sensor mode must not invent a hardware distance measurement.
        # The user positions the target; proximity gate is disabled only for sensor bench checks.
        controller = Controller(sensor, robot,
                                min_clearance_cm=0 if args.mode == "sensor" else 20)
        controller._update(simulated_proximity=(args.mode == "sensor"))
        try:
            if args.web:
                from .web import serve
                serve(controller, args.port)
            else:
                print(json.dumps({"mode": args.mode, **controller.measure()}, indent=2))
        finally:
            robot.close()


if __name__ == "__main__":
    main()
