
import sqlite3
import json


DB_NAME = "skyguard.db"


def initialize_database():

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    # Create frame storage table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS frames (
            frame_id INTEGER PRIMARY KEY,
            timestamp TEXT,
            location TEXT,
            latitude REAL,
            longitude REAL,
            altitude REAL,
            battery REAL,
            description TEXT,
            objects TEXT
        )
    """)

    # Create security alerts table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT,
            priority TEXT,
            location TEXT,
            timestamp TEXT,
            message TEXT,
            UNIQUE(type, location, timestamp)
        )
    """)

    connection.commit()
    connection.close()


def save_data(frames, events, alerts):

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    for frame, event in zip(frames, events):

        objects = json.dumps(event["objects"])

        cursor.execute("""
            INSERT OR REPLACE INTO frames
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            frame["frame_id"],
            frame["timestamp"],
            frame["location"],
            frame["latitude"],
            frame["longitude"],
            frame["altitude"],
            frame["battery"],
            frame["description"],
            objects
        ))

    for alert in alerts:

        cursor.execute("""
            INSERT OR IGNORE INTO alerts
            (type, priority, location, timestamp, message)
            VALUES (?, ?, ?, ?, ?)
        """, (
            alert["type"],
            alert["priority"],
            alert["location"],
            alert["timestamp"],
            alert["message"]
        ))

    connection.commit()
    connection.close()


def search_frames(object_name):

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM frames
        WHERE objects LIKE ?
        ORDER BY timestamp
    """, ("%" + object_name + "%",))

    results = cursor.fetchall()

    connection.close()

    return results


def get_all_frames():

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM frames
        ORDER BY timestamp
    """)

    results = cursor.fetchall()

    connection.close()

    return results


def get_all_alerts():

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM alerts
        ORDER BY timestamp
    """)

    results = cursor.fetchall()

    connection.close()

    return results


def search_frames_by_time(start_time, end_time):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM frames
        WHERE timestamp BETWEEN ? AND ?
        ORDER BY timestamp
    """, (start_time, end_time))

    results = cursor.fetchall()
    connection.close()

    return results
