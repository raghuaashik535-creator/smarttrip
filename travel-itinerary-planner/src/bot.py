from .user_profile import UserProfile
from typing import Dict
import uuid

class VoyagerChatbot:
    """Intelligent chatbot for initial user assessment and ongoing interaction"""

    def __init__(self):
        self.questions = {
            'travel_goals': {
                'question': "What are your main travel goals? (Select all that apply)",
                'options': ['relaxation', 'adventure', 'culture', 'food', 'spiritual', 'professional'],
                'multi_select': True
            },
            'budget': {
                'question': "What's your total trip budget?",
                'type': 'number',
                'unit': 'USD'
            },
            'daily_spend': {
                'question': "What's your preferred daily spending limit?",
                'type': 'number',
                'unit': 'USD'
            },
            'budget_flexibility': {
                'question': "How flexible are you with your budget? (0-10, where 10 is very flexible)",
                'type': 'range',
                'min': 0,
                'max': 10
            },
            'travel_style': {
                'question': "What's your preferred travel style?",
                'options': ['luxury', 'comfort', 'budget', 'mixed'],
                'multi_select': False
            },
            'interests': {
                'question': "What are your interests? (Select all that apply)",
                'options': ['art', 'nature', 'food', 'nightlife', 'history', 'spirituality', 'sports', 'wellness'],
                'multi_select': True
            },
            'mobility': {
                'question': "Do you have any mobility constraints?",
                'options': ['full', 'limited', 'wheelchair'],
                'multi_select': False
            },
            'dietary_needs': {
                'question': "Any dietary requirements or preferences?",
                'options': ['vegetarian', 'vegan', 'halal', 'kosher', 'gluten-free', 'none'],
                'multi_select': True
            },
            'fear_factors': {
                'question': "Any fears or concerns that might affect activities?",
                'options': ['heights', 'water', 'crowds', 'flying', 'none'],
                'multi_select': True
            },
            'chronotype': {
                'question': "Are you an early riser or night owl?",
                'options': ['early_riser', 'night_owl', 'flexible'],
                'multi_select': False
            },
            'activity_intensity': {
                'question': "What's your preferred activity intensity? (1-10, where 10 is very intense)",
                'type': 'range',
                'min': 1,
                'max': 10
            },
            'companions': {
                'question': "Who will you be traveling with?",
                'options': ['solo', 'couple', 'family', 'group'],
                'multi_select': False
            },
            'group_size': {
                'question': "If traveling with others, how many people total?",
                'type': 'number',
                'min': 1,
                'max': 20
            }
        }

    def conduct_initial_assessment(self) -> UserProfile:
        """Conduct comprehensive initial user assessment"""
        print("🌟 Welcome to Voyager - Your AI Travel Companion!")
        print("Let's create your personalized travel profile.\n")

        user_id = str(uuid.uuid4())[:8]
        profile = UserProfile(user_id)

        assessment_data = {}

        # Travel Goals
        print(self.questions['travel_goals']['question'])
        goals = self._get_multi_select_input(self.questions['travel_goals']['options'])
        assessment_data['travel_goals'] = goals

        # Budget
        assessment_data['total_budget'] = self._get_number_input(
            self.questions['budget']['question'], min_val=100
        )
        assessment_data['daily_spend_limit'] = self._get_number_input(
            self.questions['daily_spend']['question'], min_val=10
        )
        assessment_data['budget_flexibility'] = self._get_range_input(
            self.questions['budget_flexibility']['question'], 0, 10
        ) / 10.0

        # Travel Style
        print(f"\n{self.questions['travel_style']['question']}")
        style = self._get_single_select_input(self.questions['travel_style']['options'])
        assessment_data['travel_style'] = style

        # Interests
        print(f"\n{self.questions['interests']['question']}")
        interests = self._get_multi_select_input(self.questions['interests']['options'])
        assessment_data['interests'] = interests

        # Constraints
        constraints = {}

        print(f"\n{self.questions['mobility']['question']}")
        constraints['mobility'] = self._get_single_select_input(self.questions['mobility']['options'])

        print(f"\n{self.questions['dietary_needs']['question']}")
        dietary = self._get_multi_select_input(self.questions['dietary_needs']['options'])
        constraints['dietary_needs'] = [d for d in dietary if d != 'none']

        print(f"\n{self.questions['fear_factors']['question']}")
        fears = self._get_multi_select_input(self.questions['fear_factors']['options'])
        constraints['fear_factors'] = [f for f in fears if f != 'none']

        assessment_data['constraints'] = constraints

        # Energy Profile
        energy_profile = {}

        print(f"\n{self.questions['chronotype']['question']}")
        energy_profile['chronotype'] = self._get_single_select_input(self.questions['chronotype']['options'])

        energy_profile['activity_intensity'] = self._get_range_input(
            self.questions['activity_intensity']['question'], 1, 10
        )

        energy_profile['rest_preference'] = 8  # Default 8 hours rest

        assessment_data['energy_profile'] = energy_profile

        # Companions
        companions = {}

        print(f"\n{self.questions['companions']['question']}")
        companions['type'] = self._get_single_select_input(self.questions['companions']['options'])

        if companions['type'] != 'solo':
            companions['group_size'] = self._get_number_input(
                self.questions['group_size']['question'], min_val=2, max_val=20
            )
        else:
            companions['group_size'] = 1

        companions['age_ranges'] = []
        companions['special_needs'] = []

        assessment_data['companions'] = companions

        # Initialize profile
        profile.initial_assessment(assessment_data)

        print(f"\n✅ Profile created successfully! Your user ID: {user_id}")
        return profile

    def _get_multi_select_input(self, options: list) -> list:
        """Get multi-select input from user"""
        print("Options:")
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")

        print("Enter numbers separated by commas (e.g., 1,3,5):")
        while True:
            try:
                choices = input("> ").strip().split(',')
                indices = [int(c.strip()) - 1 for c in choices]
                if all(0 <= i < len(options) for i in indices):
                    return [options[i] for i in indices]
                else:
                    print("Invalid choice(s). Please try again.")
            except ValueError:
                print("Please enter numbers separated by commas.")

    def _get_single_select_input(self, options: list) -> str:
        """Get single select input from user"""
        print("Options:")
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")

        print("Enter your choice (number):")
        while True:
            try:
                choice = int(input("> ").strip()) - 1
                if 0 <= choice < len(options):
                    return options[choice]
                else:
                    print("Invalid choice. Please try again.")
            except ValueError:
                print("Please enter a number.")

    def _get_number_input(self, question: str, min_val: int = 0, max_val: int = None) -> int:
        """Get number input from user"""
        print(f"{question}")
        while True:
            try:
                value = int(input("> ").strip())
                if value >= min_val and (max_val is None or value <= max_val):
                    return value
                else:
                    print(f"Please enter a value between {min_val} and {max_val or 'unlimited'}.")
            except ValueError:
                print("Please enter a valid number.")

    def _get_range_input(self, question: str, min_val: int, max_val: int) -> int:
        """Get range input from user"""
        print(f"{question} ({min_val}-{max_val})")
        while True:
            try:
                value = int(input("> ").strip())
                if min_val <= value <= max_val:
                    return value
                else:
                    print(f"Please enter a value between {min_val} and {max_val}.")
            except ValueError:
                print("Please enter a valid number.")

    def process_trip_feedback(self, profile: UserProfile, destination: str):
        """Process feedback after trip completion"""
        print(f"\n📊 How was your trip to {destination}? Let's learn from your experience!")

        feedback_data = {
            'destination': destination,
            'activities': [],
            'ratings': {},
            'budget_adherence': 0.0,
            'surprise_favorites': [],
            'avoid_next_time': []
        }

        # Get activities completed
        print("Which activities did you complete? (Enter names separated by commas):")
        activities = input("> ").strip().split(',')
        feedback_data['activities'] = [a.strip() for a in activities if a.strip()]

        # Get ratings
        print("\nRate each activity (0-10, where 10 is amazing):")
        for activity in feedback_data['activities']:
            while True:
                try:
                    rating = float(input(f"{activity}: ").strip())
                    if 0 <= rating <= 10:
                        feedback_data['ratings'][activity] = rating
                        break
                    else:
                        print("Please enter a rating between 0 and 10.")
                except ValueError:
                    print("Please enter a valid number.")

        # Budget adherence
        feedback_data['budget_adherence'] = self._get_range_input(
            "How well did you stick to your budget? (0-10, where 10 is perfectly on budget)", 0, 10
        ) / 10.0

        # Surprise favorites
        print("\nAny activities that were surprisingly amazing? (Enter names separated by commas, or press Enter for none):")
        favorites = input("> ").strip()
        if favorites:
            feedback_data['surprise_favorites'] = [f.strip() for f in favorites.split(',') if f.strip()]

        # Avoid next time
        print("\nAny activities you'd avoid next time? (Enter names separated by commas, or press Enter for none):")
        avoids = input("> ").strip()
        if avoids:
            feedback_data['avoid_next_time'] = [a.strip() for a in avoids.split(',') if a.strip()]

        # Update profile
        profile.update_from_trip_feedback(feedback_data)
        print("✅ Thanks for the feedback! Your preferences have been updated for future trips.")