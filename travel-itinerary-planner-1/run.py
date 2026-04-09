from src.bot import TravelChatbot
from src.planner import ItineraryPlanner
from src.adapter import AdaptationEngine

class TravelAI:
    def __init__(self):
        self.chatbot = TravelChatbot()
        self.planner = ItineraryPlanner()
        self.adapter = AdaptationEngine()

    def run(self):
        user = self.chatbot.interact()
        itinerary = self.planner.generate_itinerary(user)
        print("\nInitial Itinerary:")
        print(itinerary)

        updated = self.adapter.adapt(itinerary, "Chennai")
        print("\nUpdated Itinerary:")
        print(updated)

if __name__ == "__main__":
    app = TravelAI()
    app.run()