from datetime import datetime
from typing import List, Dict, Optional
import json

class UserProfile:
    """Advanced user profiling engine for Voyager AI Travel Companion"""

    def __init__(self, user_id: str):
        self.user_id = user_id
        self.created_at = datetime.now()

        # Travel Goals
        self.travel_goals = []  # ['relaxation', 'adventure', 'culture', 'food', 'spiritual', 'professional']

        # Budget Parameters
        self.total_budget = 0
        self.daily_spend_limit = 0
        self.budget_flexibility = 0.0  # 0-1 scale

        # Travel Style
        self.travel_style = ""  # 'luxury', 'comfort', 'budget', 'mixed'

        # Interests
        self.interests = []  # ['art', 'nature', 'food', 'nightlife', 'history', 'spirituality', 'sports', 'wellness']

        # Constraints
        self.constraints = {
            'mobility': '',  # 'full', 'limited', 'wheelchair'
            'dietary_needs': [],  # ['vegetarian', 'vegan', 'halal', 'gluten-free']
            'language_comfort': [],  # languages comfortable with
            'fear_factors': []  # ['heights', 'water', 'crowds', 'flying']
        }

        # Energy Profile
        self.energy_profile = {
            'chronotype': '',  # 'early_riser', 'night_owl', 'flexible'
            'activity_intensity': 0,  # 1-10 scale
            'rest_preference': 0  # hours of rest needed per day
        }

        # Travel Companions
        self.companions = {
            'type': '',  # 'solo', 'couple', 'family', 'group'
            'group_size': 1,
            'age_ranges': [],  # for family/group dynamics
            'special_needs': []
        }

        # Learning Data (ongoing)
        self.trip_history = []
        self.activity_ratings = {}  # activity -> rating (0-10)
        self.preference_weights = {}  # learned preferences

    def initial_assessment(self, assessment_data: Dict):
        """Initialize user profile from initial assessment"""
        self.travel_goals = assessment_data.get('travel_goals', [])
        self.total_budget = assessment_data.get('total_budget', 0)
        self.daily_spend_limit = assessment_data.get('daily_spend_limit', 0)
        self.budget_flexibility = assessment_data.get('budget_flexibility', 0.0)
        self.travel_style = assessment_data.get('travel_style', '')
        self.interests = assessment_data.get('interests', [])
        self.constraints = assessment_data.get('constraints', self.constraints)
        self.energy_profile = assessment_data.get('energy_profile', self.energy_profile)
        self.companions = assessment_data.get('companions', self.companions)

    def update_from_trip_feedback(self, trip_data: Dict):
        """Learn from completed trip feedback"""
        trip_record = {
            'date': datetime.now(),
            'destination': trip_data.get('destination'),
            'activities_completed': trip_data.get('activities'),
            'ratings': trip_data.get('ratings', {}),
            'budget_adherence': trip_data.get('budget_adherence', 0.0),
            'surprise_favorites': trip_data.get('surprise_favorites', []),
            'avoid_next_time': trip_data.get('avoid_next_time', [])
        }

        self.trip_history.append(trip_record)

        # Update activity ratings
        for activity, rating in trip_data.get('ratings', {}).items():
            if activity not in self.activity_ratings:
                self.activity_ratings[activity] = []
            self.activity_ratings[activity].append(rating)

        # Update preference weights based on feedback
        self._update_preference_weights(trip_data)

    def _update_preference_weights(self, trip_data: Dict):
        """Update learned preference weights"""
        favorites = trip_data.get('surprise_favorites', [])
        avoids = trip_data.get('avoid_next_time', [])

        for fav in favorites:
            self.preference_weights[fav] = self.preference_weights.get(fav, 1.0) * 1.2

        for avoid in avoids:
            self.preference_weights[avoid] = self.preference_weights.get(avoid, 1.0) * 0.8

    def get_average_rating(self, activity: str) -> float:
        """Get average rating for an activity"""
        if activity not in self.activity_ratings:
            return 5.0  # neutral default
        return sum(self.activity_ratings[activity]) / len(self.activity_ratings[activity])

    def get_preference_score(self, activity: str) -> float:
        """Get learned preference score for an activity"""
        return self.preference_weights.get(activity, 1.0)

    def to_dict(self) -> Dict:
        """Serialize profile to dictionary"""
        return {
            'user_id': self.user_id,
            'created_at': self.created_at.isoformat(),
            'travel_goals': self.travel_goals,
            'total_budget': self.total_budget,
            'daily_spend_limit': self.daily_spend_limit,
            'budget_flexibility': self.budget_flexibility,
            'travel_style': self.travel_style,
            'interests': self.interests,
            'constraints': self.constraints,
            'energy_profile': self.energy_profile,
            'companions': self.companions,
            'trip_history': self.trip_history,
            'activity_ratings': self.activity_ratings,
            'preference_weights': self.preference_weights
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'UserProfile':
        """Deserialize profile from dictionary"""
        profile = cls(data['user_id'])
        profile.created_at = datetime.fromisoformat(data['created_at'])
        profile.travel_goals = data.get('travel_goals', [])
        profile.total_budget = data.get('total_budget', 0)
        profile.daily_spend_limit = data.get('daily_spend_limit', 0)
        profile.budget_flexibility = data.get('budget_flexibility', 0.0)
        profile.travel_style = data.get('travel_style', '')
        profile.interests = data.get('interests', [])
        profile.constraints = data.get('constraints', profile.constraints)
        profile.energy_profile = data.get('energy_profile', profile.energy_profile)
        profile.companions = data.get('companions', profile.companions)
        profile.trip_history = data.get('trip_history', [])
        profile.activity_ratings = data.get('activity_ratings', {})
        profile.preference_weights = data.get('preference_weights', {})
        return profile

    def save_to_file(self, filepath: str):
        """Save profile to JSON file"""
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)

    @classmethod
    def load_from_file(cls, filepath: str) -> 'UserProfile':
        """Load profile from JSON file"""
        with open(filepath, 'r') as f:
            data = json.load(f)
        return cls.from_dict(data)