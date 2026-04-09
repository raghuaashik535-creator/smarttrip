python c:\Users\ADMIN\Desktop\smarttrip\travel_itinerary_planner.pyimport random
from datetime import datetime, timedelta

# -----------------------------
# Mock Data Sources (Simulating APIs)
# -----------------------------

def get_weather(city):
    return random.choice(["sunny", "rainy", "cloudy"])


def get_transport_status():
    return random.choice(["on_time", "delayed"])


def get_local_events():
    return ["Food Festival", "Music Concert", "Art Exhibition"]


# -----------------------------
# User Profile
# -----------------------------

class User:
    def __init__(self, name, budget, interests, energy_level):
        self.name = name
        self.budget = budget
        self.interests = interests
        self.energy_level = energy_level


# -----------------------------
# Recommendation Engine
# -----------------------------

class RecommendationEngine:
    def __init__(self):
        self.activities = {
            "adventure": ["Hiking", "Paragliding"],
            "culture": ["Museum Visit", "Temple Tour"],
            "food": ["Street Food Tour", "Fine Dining"]
        }

    def recommend(self, interests):
        recommendations = []
        for interest in interests:
            recommendations += self.activities.get(interest, [])
        return recommendations


# -----------------------------
# Optimization Engine
# -----------------------------

class Optimizer:
    def optimize(self, activities, budget):
        max_activities = max(1, budget // 50)
        return activities[:max_activities]


# -----------------------------
# Itinerary Planner
# -----------------------------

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


# -----------------------------
# Real-Time Adaptation Engine
# -----------------------------

class AdaptationEngine:
    def adapt(self, itinerary, city):
        weather = get_weather(city)
        transport = get_transport_status()

        print(f"\n[REAL-TIME UPDATE] Weather: {weather}, Transport: {transport}")

        if weather == "rainy":
            for day in itinerary:
                itinerary[day] = ["Museum Visit" if act == "Hiking" else act for act in itinerary[day]]

        if transport == "delayed":
            print("Transport delay detected. Adjusting schedule...")

        return itinerary


# -----------------------------
# Chatbot Interface
# -----------------------------

class TravelChatbot:
    def interact(self):
        name = input("Enter your name: ").strip()
        budget = int(input("Enter your budget: "))
        interests = [interest.strip() for interest in input("Enter interests (comma-separated): ").split(",") if interest.strip()]
        energy = int(input("Energy level (1-10): "))

        return User(name, budget, interests, energy)


# -----------------------------
# Main System
# -----------------------------

class TravelAI:
    def __init__(self):
        self.chatbot = TravelChatbot()
        self.planner = ItineraryPlanner()
        self.adapter = AdaptationEngine()

    def run(self):
        user = self.chatbot.interact()

        itinerary = self.planner.generate_itinerary(user)
        print("\nInitial Itinerary:")
        for date, plans in itinerary.items():
            print(f"{date}: {plans}")

        updated = self.adapter.adapt(itinerary, "Chennai")
        print("\nUpdated Itinerary:")
        for date, plans in updated.items():
            print(f"{date}: {plans}")


# -----------------------------
# Run Application
# -----------------------------

if __name__ == "__main__":
    app = TravelAI()
    app.run()
