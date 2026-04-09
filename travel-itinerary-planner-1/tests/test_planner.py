import unittest
from src.planner import ItineraryPlanner
from src.user import User

class TestItineraryPlanner(unittest.TestCase):

    def setUp(self):
        self.planner = ItineraryPlanner()
        self.user = User(name="Alice", budget=200, interests=["food", "culture"], energy_level=5)

    def test_generate_itinerary_length(self):
        itinerary = self.planner.generate_itinerary(self.user, days=3)
        self.assertEqual(len(itinerary), 3)

    def test_itinerary_contains_recommended_activities(self):
        itinerary = self.planner.generate_itinerary(self.user, days=3)
        for day, activities in itinerary.items():
            for activity in activities:
                self.assertIn(activity, ["Street Food Tour", "Fine Dining", "Museum Visit", "Temple Tour"])

    def test_itinerary_budget_limit(self):
        self.user.budget = 100  # Set a lower budget
        itinerary = self.planner.generate_itinerary(self.user, days=3)
        total_cost = sum(50 for _ in itinerary.values())  # Assuming each activity costs 50
        self.assertLessEqual(total_cost, self.user.budget)

if __name__ == '__main__':
    unittest.main()