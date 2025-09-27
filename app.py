from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# Sample buses data with simple routes
buses = [
    {"id": 1, "lat": 12.914, "lon": 74.856, "ghost": False, "route": [[12.914,74.856],[12.915,74.857],[12.916,74.858]]},
    {"id": 2, "lat": 12.917, "lon": 74.860, "ghost": True, "route": [[12.917,74.860]]},  # ghost bus
    {"id": 3, "lat": 12.920, "lon": 74.850, "ghost": False, "route": [[12.920,74.850],[12.921,74.851],[12.922,74.852]]},
    {"id": 4, "lat": 12.922, "lon": 74.855, "ghost": False, "route": [[12.922,74.855],[12.923,74.856],[12.924,74.857]]},
    {"id": 5, "lat": 12.925, "lon": 74.853, "ghost": False, "route": [[12.925,74.853],[12.926,74.854],[12.927,74.855]]},
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_buses")
def get_buses():
    # Randomly keep ghost bus status, others moving along route
    for bus in buses:
        if not bus["ghost"]:
            route = bus["route"]
            bus["lat"], bus["lon"] = route[(route.index([bus["lat"], bus["lon"]]) + 1) % len(route)]
    return jsonify(buses)

if __name__ == "__main__":
    app.run(debug=True)