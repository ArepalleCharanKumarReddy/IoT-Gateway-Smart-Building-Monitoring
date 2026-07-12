import pandas as pd
import numpy as np
import os
import time
import joblib
import warnings

warnings.filterwarnings("ignore")

from sklearn.ensemble import IsolationForest
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score
from sklearn.metrics import confusion_matrix

import matplotlib.pyplot as plt
import seaborn as sns


DATA_FILE = "sensor_log.csv"

MODEL_DIR = "models"
METRICS_DIR = "metrics"

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(METRICS_DIR, exist_ok=True)

ANOMALY_MODEL_PATH = MODEL_DIR + "/anomaly_model.pkl"
OCC_MODEL_PATH = MODEL_DIR + "/occupancy_model.pkl"
SCALER_PATH = MODEL_DIR + "/occupancy_scaler.pkl"


print("\nEdge AI Engine Starting\n")


# ------------------------------------------------
# Load Dataset
# ------------------------------------------------

def load_dataset():

    data = pd.read_csv(DATA_FILE)

    data = data.ffill()

    return data


# ------------------------------------------------
# Train Models
# ------------------------------------------------

def train_models():

    print("Training AI models...")

    data = load_dataset()

    # -----------------------------
    # Anomaly Detection
    # -----------------------------

    anomaly_features = data[
        ["temperature","humidity","gas","smoke","distance"]
    ]

    anomaly_model = IsolationForest(contamination=0.05)

    anomaly_model.fit(anomaly_features)

    joblib.dump(anomaly_model, ANOMALY_MODEL_PATH)

    print("Anomaly model trained")


    # -----------------------------
    # Occupancy Prediction
    # -----------------------------

    X = data[["motion","door","distance"]]

    y = data["occupancy"]

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled,
        y,
        test_size=0.2,
        random_state=42
    )

    occ_model = LogisticRegression(max_iter=200)

    occ_model.fit(X_train, y_train)

    joblib.dump(occ_model, OCC_MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)

    print("Occupancy model trained")


    # -----------------------------
    # Model Evaluation
    # -----------------------------

    y_pred = occ_model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)

    cm = confusion_matrix(y_test, y_pred)


    metrics_text = f"""
Occupancy Model Evaluation

Accuracy  : {acc:.4f}
Precision : {prec:.4f}
Recall    : {rec:.4f}
F1 Score  : {f1:.4f}

Confusion Matrix
----------------
TN : {cm[0][0]}
FP : {cm[0][1]}
FN : {cm[1][0]}
TP : {cm[1][1]}
"""

    with open(METRICS_DIR + "/occupancy_metrics.txt", "w") as f:
        f.write(metrics_text)

    # Save CSV

    cm_df = pd.DataFrame(
        cm,
        index=["Actual 0","Actual 1"],
        columns=["Predicted 0","Predicted 1"]
    )

    cm_df.to_csv(METRICS_DIR + "/confusion_matrix.csv")

    # Save Confusion Matrix Image

    plt.figure(figsize=(5,4))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Pred 0","Pred 1"],
        yticklabels=["Actual 0","Actual 1"]
    )

    plt.title("Occupancy Confusion Matrix")

    plt.ylabel("Actual")
    plt.xlabel("Predicted")

    plt.savefig(METRICS_DIR + "/confusion_matrix.png")

    plt.close()

    print("\nModel evaluation saved")

    return anomaly_model, occ_model, scaler


# ------------------------------------------------
# Load Models
# ------------------------------------------------

def load_models():

    if os.path.exists(ANOMALY_MODEL_PATH):

        anomaly_model = joblib.load(ANOMALY_MODEL_PATH)

        occ_model = joblib.load(OCC_MODEL_PATH)

        scaler = joblib.load(SCALER_PATH)

        print("Models Loaded")

    else:

        anomaly_model, occ_model, scaler = train_models()

    return anomaly_model, occ_model, scaler


anomaly_model, occ_model, scaler = load_models()


# ------------------------------------------------
# Real-time Inference
# ------------------------------------------------

def analyze_latest():

    data = load_dataset()

    row = data.iloc[-1]

    temp = row["temperature"]
    hum = row["humidity"]
    gas = row["gas"]
    smoke = row["smoke"]
    dist = row["distance"]

    motion = row["motion"]
    door = row["door"]


    anomaly_input = pd.DataFrame(
        [[temp,hum,gas,smoke,dist]],
        columns=["temperature","humidity","gas","smoke","distance"]
    )

    anomaly = anomaly_model.predict(anomaly_input)[0]


    occ_input = pd.DataFrame(
        [[motion,door,dist]],
        columns=["motion","door","distance"]
    )

    occ_scaled = scaler.transform(occ_input)

    occ_prob = occ_model.predict_proba(occ_scaled)[0][1]


    print("\n========== Edge AI Analysis ==========")

    if anomaly == -1:

        print("Environmental Status : Anomaly Detected")

    else:

        print("Environmental Status : Normal")

    print("Occupancy Probability :", round(occ_prob,3))

    print("=======================================")


# ------------------------------------------------
# Continuous Monitoring
# ------------------------------------------------

while True:

    analyze_latest()

    time.sleep(10)
