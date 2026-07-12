import streamlit as st
import pandas as pd
import plotly.express as px
import time
import os

DATA_FILE = "sensor_log.csv"

st.set_page_config(
    page_title="Smart Building IoT Dashboard",
    layout="wide"
)

st.title("Smart Building IoT Monitoring System")

st.sidebar.header("System Status")

if not os.path.exists(DATA_FILE):
    st.error("Sensor data file not found")
    st.stop()


def load_data():
    data = pd.read_csv(DATA_FILE)
    return data


data = load_data()

latest = data.iloc[-1]

st.sidebar.write("Last Update:")
st.sidebar.write(latest["timestamp"])


# -------------------------
# Latest Sensor Values
# -------------------------

st.header("Latest Sensor Data")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Temperature", f"{latest['temperature']} °C")
col2.metric("Humidity", f"{latest['humidity']} %")
col3.metric("Gas Level", latest["gas"])
col4.metric("Smoke Level", latest["smoke"])

col5, col6 = st.columns(2)

col5.metric("Distance", f"{latest['distance']} cm")
col6.metric("Occupancy", latest["occupancy"])


# -------------------------
# Sensor Trends
# -------------------------

st.header("Sensor Trends")

fig_temp = px.line(
    data,
    x="timestamp",
    y="temperature",
    title="Temperature Trend"
)

st.plotly_chart(fig_temp, use_container_width=True)


fig_humidity = px.line(
    data,
    x="timestamp",
    y="humidity",
    title="Humidity Trend"
)

st.plotly_chart(fig_humidity, use_container_width=True)


fig_gas = px.line(
    data,
    x="timestamp",
    y="gas",
    title="Gas Level Trend"
)

st.plotly_chart(fig_gas, use_container_width=True)


fig_smoke = px.line(
    data,
    x="timestamp",
    y="smoke",
    title="Smoke Level Trend"
)

st.plotly_chart(fig_smoke, use_container_width=True)


# -------------------------
# Occupancy Analysis
# -------------------------

st.header("Occupancy Analysis")

fig_occ = px.line(
    data,
    x="timestamp",
    y="occupancy",
    title="Occupancy Behaviour"
)

st.plotly_chart(fig_occ, use_container_width=True)


# -------------------------
# Auto Refresh
# -------------------------

time.sleep(5)
st.rerun()
