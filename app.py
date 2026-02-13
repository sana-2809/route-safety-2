# app.py

import streamlit as st
from google_service import get_place_suggestions, fetch_place_data
from logic import calculate_safety

st.set_page_config(page_title="Night-Time Area Safety Analyzer", layout="centered")

st.title("🌃 AI-Based Night-Time Area Safety Analyzer")
st.write("Assess safety based on activity levels, infrastructure presence, and engagement indicators.")

# -------------------------------
# User Input
# -------------------------------

user_input = st.text_input("Enter Place Name")

time_segment = st.selectbox(
    "Select Time Range",
    [
        "Evening (5PM - 9PM)",
        "Night (9PM - 12AM)",
        "After Midnight (12AM - 5AM)",
        "Early Morning (5AM - 9AM)"
    ]
)

# -------------------------------
# Autocomplete Suggestions
# -------------------------------

if user_input:

    suggestions = get_place_suggestions(user_input)

    if suggestions:

        place_map = {
            s["description"]: s["place_id"]
            for s in suggestions
        }

        selected_place = st.selectbox(
            "Select Location",
            list(place_map.keys())
        )

        # -------------------------------
        # Analyze Button
        # -------------------------------

        if st.button("Analyze Safety"):

            place_id = place_map[selected_place]

            with st.spinner("Fetching real-time Google Places data..."):
                metrics = fetch_place_data(place_id)

            if metrics is None:
                st.error("Could not fetch data for this location.")
            else:
                score, level, reasoning = calculate_safety(metrics, time_segment)

                st.subheader("📊 Safety Analysis Result")

                st.metric("Safety Score", f"{score}/100")

                if level == "Safe":
                    st.success(f"🟢 {level}")
                elif level == "Moderate":
                    st.warning(f"🟡 {level}")
                else:
                    st.error(f"🔴 {level}")

                st.subheader("🔎 Factors Considered")
                st.write(reasoning)

    else:
        st.warning("No suggestions found. Try a more specific place name.")
