"""Local dashboard. Not exposed to the Internet; no images or personal identifiers."""
from flask import Flask, jsonify, render_template
from threading import Thread


def create_app(controller):
    app = Flask(__name__, template_folder="templates")
    app.config["MAX_CONTENT_LENGTH"] = 4096

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/api/status")
    def status():
        return jsonify(controller.snapshot())

    @app.post("/api/measure")
    def measure():
        if controller.measurement_lock.locked() or controller.snapshot()["mode"] in ("MEASURING", "CHECKING"):
            return jsonify({"error": "Busy"}), 409
        Thread(target=controller.measure, daemon=True).start()
        return jsonify({"accepted": True}), 202

    @app.post("/api/stop")
    def stop():
        controller.stop()
        return jsonify(controller.snapshot())

    @app.post("/api/reset")
    def reset():
        controller.reset()
        return jsonify(controller.snapshot())

    return app


def serve(controller, port=5050):
    app = create_app(controller)
    # localhost only, never enable debug / external bind for actuator controls
    app.run(host="127.0.0.1", port=port, debug=False, use_reloader=False, threaded=True)
