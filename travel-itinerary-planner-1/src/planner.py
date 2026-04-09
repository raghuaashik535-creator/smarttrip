class ItineraryPlanner:
    def __init__(self):
        self.recommender = RecommendationEngine()
        self.optimizer = Optimizer()

    def generate_itinerary(self, user, days=3):
        activities = self.recommender.recommend(user.interests)
        optimized = self.optimizer.optimize(activities, user.budget)

        itinerary = {}
        start_date = datetime.now()

        for i in range(days):
            day = (start_date + timedelta(days=i)).strftime("%Y-%m-%d")
            itinerary[day] = random.sample(optimized, min(len(optimized), 2))

        return itinerary