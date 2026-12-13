
import unittest

from drone_simulator import get_simulated_frames
from security_analyzer import analyze_frames


class TestSkyguardAI(unittest.TestCase):

    def setUp(self):
        self.frames = get_simulated_frames()
        self.events, self.alerts = analyze_frames(self.frames)

    def test_all_frames_processed(self):
        self.assertEqual(len(self.events), 8)

    def test_truck_detection(self):
        self.assertIn("Truck", self.events[2]["objects"])

    def test_person_detection(self):
        self.assertIn("Person", self.events[0]["objects"])

    def test_car_detection(self):
        self.assertIn("Car", self.events[6]["objects"])

    def test_nighttime_loitering_alert(self):
        self.assertTrue(
            any(alert["type"] == "Possible Loitering"
                for alert in self.alerts)
        )

    def test_alert_location(self):
        self.assertTrue(
            any(alert["location"] == "Main Gate"
                for alert in self.alerts)
        )


if __name__ == "__main__":
    unittest.main()
