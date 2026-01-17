import streamlit as st
from main import run_pipeline
import pandas as pd

# -----------------------------
# Page Configuration (ALWAYS FIRST)
# -----------------------------
st.set_page_config(
    page_title="CarePath AI | Clinical Decision Support",
    page_icon="🏥",
    layout="wide"
)

# -----------------------------
# App Branding
# -----------------------------
st.markdown(
    """
    <h1 style='text-align:center;'>🏥 CarePath AI</h1>
    <p style='text-align:center;color:gray;'>
    Preventive Healthcare Clinical Decision Support System
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# -----------------------------
# Layout Columns
# -----------------------------
left, right = st.columns([1, 2])

# -----------------------------
# Left Column – Patient Intake
# -----------------------------
with left:
    st.subheader("🧑‍⚕️ Patient Intake")

    age = st.number_input("Age", min_value=1, max_value=100, value=25)
    bp = st.number_input("Blood Pressure (mmHg)", min_value=80, max_value=200, value=120)
    heart_rate = st.number_input("Heart Rate (bpm)", min_value=40, max_value=200, value=75)
    spo2 = st.number_input("SpO₂ (%)", min_value=80.0, max_value=100.0, value=98.0)
    sleep_hours = st.slider("Sleep Hours", 0, 10, 7)
    activity_level = st.selectbox(
        "Activity Level",
        ["low", "moderate", "high"],
        index=1
    )

    analyze = st.button("🔍 Analyze Health", use_container_width=True)

    user_input = {
        "age": age,
        "bp": bp,
        "heart_rate": heart_rate,
        "spo2": spo2,
        "sleep_hours": sleep_hours,
        "activity_level": activity_level
    }

# -----------------------------
# Right Column – Clinical Dashboard
# -----------------------------
with right:
    if analyze:
        report = run_pipeline(user_input)

        st.subheader("📊 Vital Signs Overview")

        vitals_df = pd.DataFrame({
            "Metric": ["Blood Pressure", "Heart Rate", "SpO₂"],
            "Value": [bp, heart_rate, spo2]
        })
        st.bar_chart(vitals_df.set_index("Metric"))

        st.subheader("🚦 Overall Risk Level")
        risk = report["Risk Level"]

        if risk == "Low":
            st.success("🟢 Low Risk")
        elif risk == "Moderate":
            st.warning("🟡 Moderate Risk")
        else:
            st.error("🔴 High / Critical Risk")

        st.subheader("⚠️ Risk Factors")
        if report["Reasons"]:
            for r in report["Reasons"]:
                st.warning(r)
        else:
            st.success("No significant risk factors detected")

        st.subheader("💡 Recommendations")
        if report["Recommendations"]:
            for rec in report["Recommendations"]:
                st.info(rec)
        else:
            st.success("No immediate lifestyle risks detected")

        st.caption("⚠️ This is not a medical diagnosis")
