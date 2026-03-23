# Generated from: PumpdataGenerator.ipynb
# Converted at: 2026-03-23T17:13:58.037Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# -------------------------------
# SIMPLE DATA GENERATOR (shortened)
# -------------------------------
class CentrifugalPumpDataGenerator:
    def __init__(self):
        self.normal_ranges = {
            'discharge_pressure': (85, 95),
            'suction_pressure': (15, 25),
            'flow_rate': (450, 550),
            'motor_current': (180, 220),
        }

    def generate_data(self, rows=1000):
        data = {}
        for param, (min_val, max_val) in self.normal_ranges.items():
            data[param] = np.random.uniform(min_val, max_val, rows)

        data['timestamp'] = pd.date_range(start='2023-01-01', periods=rows, freq='15min')
        return pd.DataFrame(data)


# -------------------------------
# ANALYSIS FUNCTION
# -------------------------------
def analyze_data(df):
    df = df.copy()

    # Ensure timestamp exists
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')

    # Derived features
    if 'discharge_pressure' in df.columns and 'suction_pressure' in df.columns:
        df['differential_pressure'] = df['discharge_pressure'] - df['suction_pressure']

    if 'flow_rate' in df.columns and 'motor_current' in df.columns:
        df['efficiency_indicator'] = df['flow_rate'] / df['motor_current']

    # Simple status logic
    df['status'] = 'Normal'

    if 'bearing_temp' in df.columns:
        df.loc[df['bearing_temp'] > 90, 'status'] = 'Warning'

    if 'vibration_x' in df.columns:
        df.loc[df['vibration_x'] > 0.3, 'status'] = 'Critical'

    return df


# -------------------------------
# STREAMLIT UI
# -------------------------------
st.title("🛢️ Pump / Oil Well Data Analyzer")

option = st.radio("Choose data source:", ["Upload CSV", "Generate Sample Data"])

# -------------------------------
# OPTION 1: UPLOAD CSV
# -------------------------------
if option == "Upload CSV":
    uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        st.subheader("📄 Raw Data")
        st.write(df.head())

        analyzed_df = analyze_data(df)

        st.subheader("🔍 Analyzed Data")
        st.write(analyzed_df.head())

        st.subheader("📊 Statistics")
        st.write(analyzed_df.describe())

        # Plot example
        if 'timestamp' in analyzed_df.columns and 'flow_rate' in analyzed_df.columns:
            st.subheader("📈 Flow Rate Over Time")
            st.line_chart(analyzed_df.set_index('timestamp')['flow_rate'])

        # Status distribution
        st.subheader("⚠️ Status Count")
        st.bar_chart(analyzed_df['status'].value_counts())


# -------------------------------
# OPTION 2: GENERATE DATA
# -------------------------------
else:
    generator = CentrifugalPumpDataGenerator()
    df = generator.generate_data(1000)

    st.subheader("📄 Generated Data")
    st.write(df.head())

    analyzed_df = analyze_data(df)

    st.subheader("🔍 Analyzed Data")
    st.write(analyzed_df.head())

    st.subheader("📊 Statistics")
    st.write(analyzed_df.describe())

    st.subheader("📈 Flow Rate Over Time")
    st.line_chart(analyzed_df.set_index('timestamp')['flow_rate'])

    st.subheader("⚠️ Status Count")
    st.bar_chart(analyzed_df['status'].value_counts())