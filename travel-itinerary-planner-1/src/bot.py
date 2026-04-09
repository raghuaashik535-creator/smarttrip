class TravelChatbot:
    def interact(self):
        name = input("Enter your name: ")
        budget = int(input("Enter your budget: "))
        interests = input("Enter interests (comma-separated): ").split(",")
        energy = int(input("Energy level (1-10): "))

        return User(name, budget, interests, energy)