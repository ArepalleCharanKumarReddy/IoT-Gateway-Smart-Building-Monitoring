# Development of an IoT Gateway Framework for Smart Building Monitoring

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![ESP32](https://img.shields.io/badge/ESP32-IoT-red)
![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-Gateway-green?logo=raspberrypi)
![MQTT](https://img.shields.io/badge/MQTT-Communication-purple)
![BLE](https://img.shields.io/badge/Bluetooth-Low%20Energy-blue)
![Edge AI](https://img.shields.io/badge/Edge-AI-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)

An end-to-end **Edge AI-enabled IoT Gateway Framework** for **Smart Building Monitoring** that integrates **ESP32-based sensing**, **Raspberry Pi gateway processing**, **MQTT and BLE communication**, **real-time data processing**, **machine learning-based analytics**, and an **interactive Streamlit dashboard** for intelligent environmental monitoring.

## Project Overview

Modern smart buildings require continuous monitoring of environmental conditions, occupancy behaviour, and safety parameters while ensuring low latency and efficient resource utilization.

This project presents a complete **Edge AI-enabled IoT Gateway Framework** that combines embedded systems, IoT communication, edge computing, machine learning, and real-time visualization into a unified architecture.

The proposed framework consists of multiple layers:

- **Sensing Layer** – Collects real-time environmental data using multiple sensors connected to an ESP32.
- **Communication Layer** – Transfers sensor data using MQTT over Wi-Fi while simultaneously supporting Bluetooth Low Energy (BLE) communication.
- **Gateway Layer** – Raspberry Pi receives sensor data, performs validation, filtering, normalization, aggregation, feature extraction, and exposes processed information through an HTTP API.
- **Edge AI Layer** – Machine learning models perform anomaly detection and occupancy prediction directly at the gateway.
- **Application Layer** – A Streamlit dashboard provides real-time visualization of sensor readings, trends, and intelligent insights.

The framework minimizes cloud dependency by executing computation near the data source, enabling faster response times, improved scalability, and efficient smart building monitoring.

## Key Features

- Multi-sensor smart building monitoring using ESP32
- Real-time acquisition of temperature, humidity, gas, smoke, motion, door status, and distance data
- MQTT-based publish-subscribe communication
- Bluetooth Low Energy (BLE) broadcasting
- Raspberry Pi-based IoT Gateway
- Device registration and monitoring
- Sensor data validation and filtering
- Data normalization and aggregation
- Real-time feature extraction
- HTTP API for processed sensor data
- Edge AI-based anomaly detection using Isolation Forest
- Occupancy prediction using Logistic Regression
- Interactive Streamlit dashboard
- Performance evaluation including latency, resource utilization, sensor reliability, and throughput analysis
- Modular and scalable layered architecture

---

# System Architecture

The proposed system follows a **five-layer Edge AI-enabled IoT Gateway Architecture** for intelligent smart building monitoring. The architecture integrates embedded sensing, IoT communication, gateway-based edge processing, machine learning, and interactive visualization into a unified framework.

<p align="center">
  <img src="images/layered_iot_gateway_architecture.png" alt="Layered IoT Gateway Architecture" width="900">
</p>

The architecture consists of the following layers:

### 1. Sensing Layer
Multiple environmental and safety sensors continuously monitor the surrounding environment.

Sensors used include:

- 🌡️ DHT11 – Temperature and Humidity
- 🚶 PIR Sensor – Motion Detection
- 🚪 IR Sensor – Door Status Detection
- 🔥 MQ Smoke Sensor – Smoke Detection
- 💨 MQ Gas Sensor – Gas Leakage Detection
- 📏 Ultrasonic Sensor – Distance Measurement

---

### 2. Edge Device Layer

An ESP32 microcontroller interfaces with all sensors, periodically collects sensor readings, formats the data into JSON, and transmits it using MQTT over Wi-Fi.

Simultaneously, Bluetooth Low Energy (BLE) broadcasting enables nearby devices to monitor sensor data without requiring cloud connectivity.

---

### 3. IoT Gateway Layer

A Raspberry Pi acts as the intelligent IoT Gateway.

The gateway performs:

- Device registration
- MQTT subscription
- Data validation
- Noise filtering
- Data normalization
- Sliding-window aggregation
- Feature extraction
- Local data storage
- HTTP API generation

This layer transforms raw sensor readings into meaningful information before forwarding them to higher-level applications.

---

### 4. Edge AI Layer

Machine learning models execute directly on the gateway.

Implemented models include:

- Isolation Forest for environmental anomaly detection
- Logistic Regression for occupancy prediction

Running inference at the edge reduces cloud dependency and improves real-time responsiveness.

---

### 5. Application Layer

A Streamlit-based dashboard provides interactive visualization of:

- Latest sensor values
- Environmental trends
- Occupancy behaviour
- Gateway monitoring

The dashboard enables real-time monitoring through an intuitive graphical interface.

---

# Communication Workflow

The complete communication workflow demonstrates how environmental data flows from physical sensors to intelligent analytics and visualization.

<p align="center">
  <img src="images/iot_communication_workflow.png" alt="IoT Communication Workflow" width="900">
</p>

The end-to-end workflow is summarized below:

```text
Environmental Sensors
        │
        ▼
ESP32 Sensor Node
        │
 MQTT over Wi-Fi
        │
        ▼
Mosquitto MQTT Broker
        │
        ▼
Raspberry Pi Gateway
        │
        ▼
Data Processing Pipeline
        │
        ▼
Edge AI Analytics
        │
        ▼
HTTP API
        │
        ▼
Streamlit Dashboard
```

### Communication Technologies

| Technology | Purpose |
|------------|---------|
| Wi-Fi | Network connectivity |
| MQTT | Real-time sensor communication |
| BLE | Local wireless broadcasting |
| HTTP | API access for dashboard |
| CSV | Local sensor data storage |

The hybrid communication architecture enables reliable, low-latency sensor communication while supporting both remote monitoring and local wireless accessibility.

---

# Hardware Prototype

The hardware prototype demonstrates the practical implementation of the proposed IoT Gateway Framework.

<p align="center">
  <img src="images/hardware_setup.png" alt="Hardware Prototype" width="700">
</p>

The experimental setup consists of an ESP32 development board interfaced with multiple environmental sensors for continuous data acquisition.

### Hardware Components

| Component | Purpose |
|-----------|---------|
| ESP32 Development Board | Sensor data acquisition and communication |
| DHT11 | Temperature and humidity sensing |
| PIR Sensor | Motion detection |
| IR Sensor | Door status monitoring |
| MQ Gas Sensor | Gas leakage detection |
| MQ Smoke Sensor | Smoke detection |
| Ultrasonic Sensor | Distance measurement |
| Raspberry Pi | IoT Gateway and Edge Processing |

The sensing unit periodically collects environmental data and transmits structured JSON messages to the Raspberry Pi gateway using MQTT. The Raspberry Pi processes the incoming data, executes machine learning inference, stores processed information locally, and serves real-time data to the visualization dashboard.

---

# Project Directory Structure

```
IoT-Gateway-Smart-Building-Monitoring
│
├── ai/
│   ├── edge_ai.py
│   ├── anomaly_model.pkl
│   ├── occupancy_model.pkl
│   └── occupancy_scaler.pkl
│
├── dashboard/
│   └── streamlit_dashboard.py
│
├── data/
│
├── docs/
│   ├── Comprehensive_Project_Report.pdf
│   └── Project_Overview_Presentation.pdf
│
├── evaluation/
│   ├── system_evaluation.py
│   ├── latency_report.csv
│   ├── resource_usage.csv
│   ├── sensor_statistics.csv
│   ├── Isolation_Forest_Confusion_Matrix.png
│   └── Logistic_Regression_Confusion_Matrix.png
│
├── firmware/
│   └── esp32/
│       └── smart_building_sensor_node.ino
│
├── gateway/
│   ├── gateway.py
│   └── sensor_log.csv
│
├── hardware/
│
├── images/
│   ├── layered_iot_gateway_architecture.png
│   ├── iot_communication_workflow.png
│   └── hardware_setup.png
│
│
├── README.md
```

Each directory is organized according to the functional architecture of the system, making the project modular, maintainable, and easy to understand.

---

# Technology Stack

## Programming Languages

- Python
- C++ (Arduino)

---

## Hardware

- ESP32 Development Board
- Raspberry Pi
- DHT11 Sensor
- PIR Motion Sensor
- IR Sensor
- MQ Gas Sensor
- MQ Smoke Sensor
- Ultrasonic Sensor

---

## Communication Technologies

- MQTT
- Wi-Fi
- Bluetooth Low Energy (BLE)
- HTTP API

---

## Software & Frameworks

- Arduino IDE
- Raspberry Pi OS
- Python
- Streamlit
- Plotly
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Paho MQTT

---

## Machine Learning

- Isolation Forest
- Logistic Regression

---

## Data Storage

- CSV Files

---

## Visualization

- Streamlit
- Plotly

---

# Hardware Components

| Component | Description |
|------------|-------------|
| ESP32 Development Board | Edge sensing and communication node |
| Raspberry Pi | IoT Gateway and Edge Processing Unit |
| DHT11 | Temperature and Humidity Sensor |
| PIR Sensor | Motion Detection |
| IR Sensor | Door Status Detection |
| MQ Gas Sensor | Gas Leakage Detection |
| MQ Smoke Sensor | Smoke Detection |
| Ultrasonic Sensor | Distance Measurement |

---

# Software Requirements

The project was developed and tested using the following software components.

| Software | Purpose |
|-----------|---------|
| Arduino IDE | ESP32 Firmware Development |
| Raspberry Pi OS | Gateway Execution |
| Python 3.x | Backend Development |
| Streamlit | Dashboard Development |
| Mosquitto MQTT Broker | Message Communication |
| Git | Version Control |

---

# Python Dependencies

The project uses the following major Python libraries:

- pandas
- numpy
- scikit-learn
- streamlit
- plotly
- paho-mqtt
- psutil
- joblib
- matplotlib

---

# Project Modules

The project is organized into multiple independent modules, each responsible for a specific functionality within the IoT Gateway Framework.

## Firmware Module

**Location**

```text
firmware/esp32/
```

This module contains the ESP32 firmware responsible for:

- Reading data from multiple environmental sensors
- Creating structured JSON messages
- Publishing sensor data using MQTT
- Broadcasting sensor information over Bluetooth Low Energy (BLE)

---

## Gateway Module

**Location**

```text
gateway/
```

The Raspberry Pi Gateway acts as the core processing unit of the system.

Major responsibilities include:

- MQTT subscription
- Device registration
- Data validation
- Data filtering
- Data normalization
- Sliding-window aggregation
- Feature extraction
- CSV data logging
- HTTP API generation

---

## Edge AI Module

**Location**

```text
ai/
```

The Edge AI module performs intelligent analytics directly on the gateway.

Implemented machine learning models include:

- Isolation Forest for anomaly detection
- Logistic Regression for occupancy prediction

The trained models are stored using Joblib for real-time inference.

---

## Dashboard Module

**Location**

```text
dashboard/
```

The dashboard provides real-time visualization of:

- Latest sensor readings
- Temperature trend
- Humidity trend
- Gas level trend
- Smoke level trend
- Occupancy analysis

The dashboard is implemented using Streamlit and Plotly.

---

## Evaluation Module

**Location**

```text
evaluation/
```

The evaluation module benchmarks the overall system by analyzing:

- Communication latency
- CPU utilization
- Memory utilization
- Sensor reliability
- Throughput
- AI model performance

# Authors

**Arepalle Charan Kumar Reddy**  
B.Tech in CSE (AI), Amrita Vishwa Vidyapeetham, Coimbatore
