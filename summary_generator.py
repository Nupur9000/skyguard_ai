
def generate_summary(events, alerts):
    total_frames = len(events)

    object_counts = {}

    for event in events:
        for obj in event["objects"]:
            if obj in object_counts:
                object_counts[obj] += 1
            else:
                object_counts[obj] = 1

    summary = "Drone Security Report\n\n"

    summary += "The drone processed " + str(total_frames) + " video frames. "

    if object_counts:
        summary += "It detected "

        object_parts = []

        for obj, count in object_counts.items():
            object_parts.append(str(count) + " " + obj + " observations")

        summary += ", ".join(object_parts) + ". "
    else:
        summary += "No objects were detected. "

    if alerts:
        summary += "The system generated " + str(len(alerts)) + " security alert(s). "

        for alert in alerts:
            summary += (
                alert["type"] + " at " +
                alert["location"] + " (" +
                alert["timestamp"] + "). "
            )
    else:
        summary += "No security alerts were generated."

    return summary
