import pandas as pd
import psutil
import time
import os
from datetime import datetime

DATA_FILE = "sensor_log.csv"
EVAL_DIR = "evaluation"

LAT_FILE = f"{EVAL_DIR}/latency_report.csv"
RES_FILE = f"{EVAL_DIR}/resource_usage.csv"
SENSOR_FILE = f"{EVAL_DIR}/sensor_statistics.csv"
AI_FILE = f"{EVAL_DIR}/ai_metrics.txt"

os.makedirs(EVAL_DIR, exist_ok=True)


# --------------------------------------------------
# 1 SYSTEM LATENCY ESTIMATION
# --------------------------------------------------

def evaluate_latency():

    data = pd.read_csv(DATA_FILE)

    timestamps = pd.to_datetime(data["timestamp"])

    diffs = timestamps.diff().dropna()

    latency_ms = diffs.dt.total_seconds() * 1000

    report = {
        "avg_latency_ms": latency_ms.mean(),
        "max_latency_ms": latency_ms.max(),
        "min_latency_ms": latency_ms.min()
    }

    df = pd.DataFrame([report])
    df.to_csv(LAT_FILE, index=False)

    print("\nLatency Evaluation Completed")


# --------------------------------------------------
# 2 GATEWAY RESOURCE USAGE
# --------------------------------------------------

def evaluate_resources():

    cpu = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory().percent

    report = {
        "timestamp": datetime.now(),
        "cpu_usage_percent": cpu,
        "memory_usage_percent": memory
    }

    df = pd.DataFrame([report])

    if os.path.exists(RES_FILE):
        df.to_csv(RES_FILE, mode='a', header=False, index=False)
    else:
        df.to_csv(RES_FILE, index=False)

    print("Resource Usage Recorded")


# --------------------------------------------------
# 3 SENSOR RELIABILITY ANALYSIS
# --------------------------------------------------

def evaluate_sensor_reliability():

    data = pd.read_csv(DATA_FILE)

    stats = {}

    sensors = [
        "temperature",
        "humidity",
        "gas",
        "smoke",
        "distance"
    ]

    for s in sensors:

        stats[f"{s}_mean"] = data[s].mean()
        stats[f"{s}_std"] = data[s].std()
        stats[f"{s}_missing"] = data[s].isna().sum()

    df = pd.DataFrame([stats])

    df.to_csv(SENSOR_FILE, index=False)

    print("Sensor Reliability Analysis Completed")


# --------------------------------------------------
# 4 AI MODEL METRICS COLLECTION
# --------------------------------------------------

def collect_ai_metrics():

    source = "metrics/occupancy_metrics.txt"

    if os.path.exists(source):

        with open(source, "r") as f:
            content = f.read()

        with open(AI_FILE, "w") as out:
            out.write("AI Model Performance\n")
            out.write(content)

        print("AI Metrics Saved")

    else:
        print("AI metrics file not found")


# --------------------------------------------------
# 5 SYSTEM THROUGHPUT
# --------------------------------------------------

def evaluate_throughput():

    data = pd.read_csv(DATA_FILE)

    total_records = len(data)

    report = f"\nSystem Throughput\nTotal Records Processed: {total_records}\n"

    with open(AI_FILE, "a") as f:
        f.write(report)

    print("Throughput Evaluation Completed")


# --------------------------------------------------
# MAIN EXECUTION
# --------------------------------------------------

def run_evaluation():

    print("\n========== SYSTEM EVALUATION ==========\n")

    evaluate_latency()

    evaluate_resources()

    evaluate_sensor_reliability()

    collect_ai_metrics()

    evaluate_throughput()

    print("\nEvaluation Reports Saved in /evaluation folder\n")


if __name__ == "__main__":

    run_evaluation()
