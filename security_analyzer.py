
from datetime import datetime


def analyze_frames(frames):

    events = []
    alerts = []

    # Remember how many times a person
    # was observed at each location
    person_observations = {}

    # Analyse each frame
    for frame in frames:

        description = frame["description"].lower()

        timestamp = datetime.strptime(
            frame["timestamp"],
            "%Y-%m-%d %H:%M:%S"
        )

        location = frame["location"]

        hour = timestamp.hour

        is_night = hour < 6 or hour >= 22

        detected_objects = []

        # Identify people
        if "person" in description or "people" in description:
            detected_objects.append("Person")

            if location not in person_observations:
                person_observations[location] = 0

            person_observations[location] += 1

        # Identify trucks
        if "truck" in description or "f150" in description:
            detected_objects.append("Truck")

        # Identify cars
        if "car" in description:
            detected_objects.append("Car")

        # Identify events
        event = {
            "frame_id": frame["frame_id"],
            "timestamp": frame["timestamp"],
            "location": location,
            "objects": detected_objects,
            "description": frame["description"]
        }

        events.append(event)

        # Check for nighttime loitering
        if (
            "Person" in detected_objects
            and is_night
            and person_observations[location] >= 2
        ):

            alert_exists = False

            for alert in alerts:
                if (
                    alert["location"] == location
                    and alert["type"] == "Possible Loitering"
                ):
                    alert_exists = True

            if not alert_exists:

                alerts.append({
                    "type": "Possible Loitering",
                    "priority": "HIGH",
                    "location": location,
                    "timestamp": frame["timestamp"],
                    "message": (
                        "Person observed repeatedly near "
                        + location
                        + " during nighttime."
                    )
                })

    return events, alerts
