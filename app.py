import streamlit as st
import joblib
import numpy as np
import pandas as pd

model = joblib.load("models/crime_model.pkl")

st.set_page_config(page_title="Smart Police System", layout="centered")

st.title("🚓 Smart Crime Prediction & Police Allocation")

# Step 1
st.subheader("🧠 Step 1: Select Time")
hour = st.selectbox("Hour", list(range(24)))

# Step 2
st.subheader("📍 Step 2: Select Areas")
zones = list(range(5))
selected_zones = st.multiselect("Choose Zones", zones, default=zones)

# Step 3
st.subheader("⚠️ Step 3: Mark Dangerous Areas")
danger_zones = st.multiselect("Your Input", selected_zones)

if st.button("🚀 Run System"):

    X = pd.DataFrame({
        'hour': [hour]*len(selected_zones),
        'zone': selected_zones
    })

    predictions = model.predict(X)

    st.subheader("🔍 Crime Prediction")

    result = []

    for i, zone in enumerate(selected_zones):
        pred = predictions[i]

        # 🔥 FINAL LOGIC
        if pred == 1 or zone in danger_zones:

            if hour >= 20 or hour <= 5:
                time_reason = "Night time (higher crime probability)"
            else:
                time_reason = "Day time"

            if zone in [1,2]:
                zone_reason = "Known hotspot area"
            else:
                zone_reason = "Normal area"

            if zone in danger_zones:
                user_reason = "User marked as dangerous"
            else:
                user_reason = "Model prediction"

            risk = "🔴 High Risk"
            reason = f"{time_reason}, {zone_reason}, {user_reason}"

        else:
            risk = "🟢 Low Risk"
            reason = "Low risk based on time and zone"

        result.append([zone, risk, reason])

    df = pd.DataFrame(result, columns=["Zone", "Risk Level", "Reason"])
    st.dataframe(df)

    # 🚓 Allocation
    st.subheader("🚓 Police Allocation")

    allocation = []
    for i, zone in enumerate(selected_zones):

        if predictions[i] == 1 or zone in danger_zones:
            officers = np.random.randint(4,6)
        else:
            officers = np.random.randint(1,3)

        allocation.append(officers)

    alloc_df = pd.DataFrame({
        "Zone": selected_zones,
        "Officers": allocation
    })

    st.dataframe(alloc_df)

    st.success("✅ Allocation based on AI + Human input")