
# SKYGUARD AI
### Intelligent Drone Security Analyst

SKYGUARD AI is a prototype that simulates a drone-based
property monitoring system.

## Features
- Simulated drone telemetry and video-frame descriptions
- Person, truck and car detection using rule-based text analysis
- Nighttime loitering alerts
- Frame-by-frame SQLite indexing
- Search by object and timestamp
- Automated incident summaries
- Streamlit security dashboard

## Technology
- Python
- Streamlit
- SQLite
- Pandas

## Run locally

Install dependencies:

pip install -r requirements.txt

Start the application:

streamlit run app.py

## Current limitations
The prototype uses simulated frame descriptions.
It does not yet process a live drone feed or perform
actual computer-vision detection.
