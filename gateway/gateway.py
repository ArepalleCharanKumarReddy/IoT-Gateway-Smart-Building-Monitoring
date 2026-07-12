import paho.mqtt.client as mqtt
import json
from datetime import datetime
import csv
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading

MQTT_BROKER = "localhost"
MQTT_TOPIC = "building/sensors"
DATA_FILE = "sensor_log.csv"

latest_data = {}

# -----------------------------
# Device Registry
# -----------------------------

devices = {}

def register_device(device_id):

    if device_id not in devices:
        devices[device_id] = {
            "registered_at": datetime.now(),
            "last_seen": None,
            "messages_received": 0
        }

def update_device(device_id):

    devices[device_id]["last_seen"] = datetime.now()
    devices[device_id]["messages_received"] += 1


# -----------------------------
# Aggregation Window
# -----------------------------

aggregation_window = {
    "temperature": [],
    "gas": [],
    "smoke": []
}

def update_aggregation(temp, gas, smoke):

    aggregation_window["temperature"].append(temp)
    aggregation_window["gas"].append(gas)
    aggregation_window["smoke"].append(smoke)

    if len(aggregation_window["temperature"]) > 20:
        aggregation_window["temperature"].pop(0)
        aggregation_window["gas"].pop(0)
        aggregation_window["smoke"].pop(0)

    avg_temp = sum(aggregation_window["temperature"]) / len(aggregation_window["temperature"])
    avg_gas = sum(aggregation_window["gas"]) / len(aggregation_window["gas"])
    avg_smoke = sum(aggregation_window["smoke"]) / len(aggregation_window["smoke"])

    return avg_temp, avg_gas, avg_smoke


# -----------------------------
# Utility Functions
# -----------------------------

def normalize(value, max_value):
    return round(value / max_value, 3)

def initialize_csv():

    if not os.path.exists(DATA_FILE):

        with open(DATA_FILE,"w",newline="") as f:

            writer = csv.writer(f)

            writer.writerow([
                "timestamp",
                "temperature",
                "humidity",
                "motion",
                "door",
                "smoke",
                "gas",
                "distance",
                "avg_temp",
                "avg_gas",
                "avg_smoke",
                "occupancy",
                "air_quality_index",
                "fire_risk"
            ])


# -----------------------------
# MQTT
# -----------------------------

def on_connect(client, userdata, flags, rc):

    print("Gateway connected to MQTT broker")

    client.subscribe(MQTT_TOPIC)


# -----------------------------
# Main Gateway Pipeline
# -----------------------------

def on_message(client, userdata, msg):

    global latest_data

    try:

        raw = msg.payload.decode()

        data = json.loads(raw)

        device_id = msg.topic

        register_device(device_id)
        update_device(device_id)

        temperature = data["temperature"]
        humidity = data["humidity"]
        motion = data["motion"]
        door = data["door"]
        smoke = data["smoke"]
        gas = data["gas"]
        distance = data["distance"]

        # -----------------------------
        # Data Validation
        # -----------------------------

        if not (-10 <= temperature <= 60):
            return

        if not (0 <= humidity <= 100):
            return

        # -----------------------------
        # Filtering
        # -----------------------------

        distance = min(distance, 400)
        gas = min(gas, 1023)
        smoke = min(smoke, 1023)

        # -----------------------------
        # Normalization
        # -----------------------------

        temp_n = normalize(temperature,50)
        gas_n = normalize(gas,1023)
        smoke_n = normalize(smoke,1023)

        # -----------------------------
        # Aggregation
        # -----------------------------

        avg_temp, avg_gas, avg_smoke = update_aggregation(
            temperature, gas, smoke
        )

        # -----------------------------
        # Timestamp
        # -----------------------------

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # -----------------------------
        # Feature Extraction
        # -----------------------------

        occupancy = 1 if motion == 1 else 0

        air_quality_index = (gas + smoke) / 2

        fire_risk = 1 if smoke > 400 else 0

        # -----------------------------
        # Logging
        # -----------------------------

        with open(DATA_FILE,"a",newline="") as f:

            writer = csv.writer(f)

            writer.writerow([
                timestamp,
                temperature,
                humidity,
                motion,
                door,
                smoke,
                gas,
                distance,
                avg_temp,
                avg_gas,
                avg_smoke,
                occupancy,
                air_quality_index,
                fire_risk
            ])

        latest_data = {
            "timestamp": timestamp,
            "temperature": temperature,
            "humidity": humidity,
            "motion": motion,
            "door": door,
            "smoke": smoke,
            "gas": gas,
            "distance": distance,
            "avg_temp": avg_temp,
            "avg_gas": avg_gas,
            "avg_smoke": avg_smoke,
            "occupancy": occupancy,
            "air_quality_index": air_quality_index,
            "fire_risk": fire_risk
        }

        # -----------------------------
        # Gateway Visualization
        # -----------------------------

        print("\n=========== Gateway Pipeline ===========")

        print("Device:", device_id)
        print("Timestamp:", timestamp)

        print("\n--- Raw Sensor Data ---")

        print("Temperature:", temperature)
        print("Humidity:", humidity)
        print("Motion:", motion)
        print("Door:", door)
        print("Smoke:", smoke)
        print("Gas:", gas)
        print("Distance:", distance)

        print("\n--- Aggregated Metrics ---")

        print("Average Temperature:", round(avg_temp,2))
        print("Average Gas:", round(avg_gas,2))
        print("Average Smoke:", round(avg_smoke,2))

        print("\n--- Derived Features ---")

        print("Occupancy:", occupancy)
        print("Air Quality Index:", air_quality_index)
        print("Fire Risk:", fire_risk)

        print("========================================")

    except Exception as e:

        print("Pipeline error:", e)


# -----------------------------
# HTTP API
# -----------------------------

class SensorAPI(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/sensors":

            self.send_response(200)
            self.send_header("Content-type","application/json")
            self.end_headers()

            response = json.dumps(latest_data)

            self.wfile.write(response.encode())

        else:

            self.send_response(404)
            self.end_headers()


def start_http_server():

    server = HTTPServer(("0.0.0.0",5000),SensorAPI)

    print("HTTP API running on port 5000")

    server.serve_forever()


# -----------------------------
# Main
# -----------------------------

initialize_csv()

client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message

client.connect(MQTT_BROKER,1883,60)

thread = threading.Thread(target=start_http_server)
thread.daemon = True
thread.start()

client.loop_forever()
