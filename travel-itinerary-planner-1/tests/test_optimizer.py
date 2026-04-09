import unittest
from src.optimizer import Optimizer

class TestOptimizer(unittest.TestCase):
    def setUp(self):
        self.optimizer = Optimizer()

    def test_optimize_with_sufficient_budget(self):
        activities = ["Hiking", "Paragliding", "Museum Visit", "Street Food Tour"]
        budget = 200  # Enough for 4 activities at $50 each
        optimized_activities = self.optimizer.optimize(activities, budget)
        self.assertEqual(len(optimized_activities), 4)

    def test_optimize_with_exact_budget(self):
        activities = ["Hiking", "Paragliding"]
        budget = 100  # Exactly enough for 2 activities at $50 each
        optimized_activities = self.optimizer.optimize(activities, budget)
        self.assertEqual(len(optimized_activities), 2)

    def test_optimize_with_insufficient_budget(self):
        activities = ["Hiking", "Paragliding", "Museum Visit"]
        budget = 50  # Not enough for even 1 activity
        optimized_activities = self.optimizer.optimize(activities, budget)
        self.assertEqual(len(optimized_activities), 1)  # Should return at least one activity

    def test_optimize_with_empty_activity_list(self):
        activities = []
        budget = 100
        optimized_activities = self.optimizer.optimize(activities, budget)
        self.assertEqual(len(optimized_activities), 0)

if __name__ == '__main__':
    unittest.main()