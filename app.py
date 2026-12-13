
import streamlit as st
import pandas as pd
from summary_generator import generate_summary
from drone_simulator import get_simulated_frames
from security_analyzer import analyze_frames

from database import (
    initialize_database,
    save_data,
    search_frames,
    get_all_frames,
    get_all_alerts,
    search_frames_by_time
)

st.set_page_config(
    page_title="SKYGUARD AI",
    page_icon="🚁",
    layout="wide"
)

st.title("🚁 SKYGUARD AI")
st.subheader("Intelligent Drone Security Analyst")

# Receive drone data
frames = get_simulated_frames()

# Analyse frames
events, alerts = analyze_frames(frames)

# Initialize and save database
initialize_database()

save_data(frames, events, alerts)

# Calculate object observations
total_objects = 0

for event in events:
    total_objects += len(event["objects"])

# Dashboard metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Frames Processed", len(frames))

with col2:
    st.metric("Security Alerts", len(alerts))

with col3:
    st.metric("Objects Detected", total_objects)

st.divider()

# Drone telemetry
st.header("Drone Telemetry")

st.success("Drone connected - Simulated data received")

st.dataframe(
    pd.DataFrame(frames),
    use_container_width=True,
    hide_index=True
)

# Detected events
st.header("Detected Events")

st.dataframe(
    pd.DataFrame(events),
    use_container_width=True,
    hide_index=True
)

# Security alerts
st.header("Security Alerts")

if alerts:

    for alert in alerts:

        st.error(
            alert["priority"]
            + " | "
            + alert["type"]
            + " | "
            + alert["location"]
            + " | "
            + alert["message"]
        )

else:

    st.success("No security alerts detected.")

st.divider()
st.header("📝 Drone Incident Summary")

report = generate_summary(events, alerts)

st.info(report)

# Database search
st.divider()

st.header("🔎 Search Indexed Frames")

search_object = st.text_input(
    "Search by object",
    placeholder="Example: Truck, Person, Car"
)

if st.button("Search Database"):

    if search_object.strip():

        results = search_frames(search_object.strip())

        if results:

            st.success(
                str(len(results))
                + " matching frames found."
            )

            columns = [
                "Frame ID", "Timestamp", "Location",
                "Latitude", "Longitude", "Altitude",
                "Battery", "Description", "Objects"
            ]

            st.dataframe(
                pd.DataFrame(results, columns=columns),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning("No matching frames found.")

    else:

        st.warning("Please enter an object name.")


st.divider()
st.header("🕒 Search Frames by Time")

start_time = st.text_input(
    "Start time",
    value="2026-12-13 00:00:00"
)

end_time = st.text_input(
    "End time",
    value="2026-12-13 23:59:59"
)

if st.button("Search by Time"):
    results = search_frames_by_time(start_time, end_time)

    if results:
        st.success(str(len(results)) + " frames found.")

        columns = [
            "Frame ID", "Timestamp", "Location",
            "Latitude", "Longitude", "Altitude",
            "Battery", "Description", "Objects"
        ]

        st.dataframe(
            pd.DataFrame(results, columns=columns),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No frames found in this time range.")


# Stored database records
st.divider()

st.header("📚 Stored Frame History")

stored_frames = get_all_frames()

st.metric("Total Indexed Frames", len(stored_frames))

st.dataframe(
    pd.DataFrame(
        stored_frames,
        columns=[
            "Frame ID", "Timestamp", "Location",
            "Latitude", "Longitude", "Altitude",
            "Battery", "Description", "Objects"
        ]
    ),
    use_container_width=True,
    hide_index=True
)
