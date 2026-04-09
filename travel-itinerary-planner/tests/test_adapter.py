import unittest
from src.adapter import AdaptationEngine

class TestAdaptationEngine(unittest.TestCase):
    def setUp(self):
        self.adapter = AdaptationEngine()

    def test_adapt_weather_rainy(self):
        itinerary = {
            "2023-10-01": ["Hiking", "Street Food Tour"],
            "2023-10-02": ["Museum Visit", "Fine Dining"]
        }
        updated_itinerary = self.adapter.adapt(itinerary, "Chennai")
        self.assertIn("Museum Visit", updated_itinerary["2023-10-01"])
        self.assertEqual(updated_itinerary["2023-10-02"], ["Museum Visit", "Fine Dining"])

    def test_adapt_transport_delayed(self):
        itinerary = {
            "2023-10-01": ["Hiking", "Street Food Tour"],
            "2023-10-02": ["Museum Visit", "Fine Dining"]
        }
        # Simulate delayed transport
        with unittest.mock.patch('src.adapter.get_transport_status', return_value='delayed'):
            updated_itinerary = self.adapter.adapt(itinerary, "Chennai")
            # Check if the itinerary remains unchanged for now
            self.assertEqual(updated_itinerary, itinerary)

if __name__ == '__main__':
    unittest.main()