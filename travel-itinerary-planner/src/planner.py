from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple
import random
import math
from .user_profile import UserProfile

class Activity:
    """Represents a travel activity with multiple attributes"""

    def __init__(self, name: str, category: str, cost: float, duration_hours: float,
                 energy_level: int, weather_dependent: bool = False, indoor_alternative: str = None):
        self.name = name
        self.category = category
        self.cost = cost
        self.duration_hours = duration_hours
        self.energy_level = energy_level  # 1-10 scale
        self.weather_dependent = weather_dependent
        self.indoor_alternative = indoor_alternative
        self.rating = 5.0  # default rating
        self.tags = []

class ItineraryGenerationEngine:
    """Multi-objective optimization engine for itinerary generation"""

    def __init__(self):
        self.activities_db = self._load_activities_database()

    def _load_activities_database(self) -> List[Activity]:
        """Load comprehensive activities database"""
        return [
            # Adventure activities
            Activity("Mountain Hiking", "adventure", 50, 4, 8, True, "Mountain Museum"),
            Activity("Scuba Diving", "adventure", 150, 3, 7, True, "Aquarium Visit"),
            Activity("Rock Climbing", "adventure", 80, 3, 9, True, "Climbing Gym"),

            # Cultural activities
            Activity("Museum Visit", "culture", 25, 2, 3, False),
            Activity("Historical Tour", "culture", 40, 3, 4, False),
            Activity("Temple Visit", "culture", 15, 1, 3, False),
            Activity("Art Gallery", "culture", 20, 2, 3, False),

            # Food activities
            Activity("Street Food Tour", "food", 35, 3, 5, False),
            Activity("Cooking Class", "food", 75, 4, 4, False),
            Activity("Fine Dining", "food", 120, 2, 2, False),
            Activity("Market Visit", "food", 10, 1, 4, False),

            # Nature activities
            Activity("National Park Visit", "nature", 30, 5, 6, True, "Botanical Garden"),
            Activity("Beach Day", "nature", 20, 6, 4, True, "Beach Museum"),
            Activity("Wildlife Safari", "nature", 100, 4, 5, True, "Wildlife Center"),

            # Wellness activities
            Activity("Yoga Session", "wellness", 25, 1.5, 3, False),
            Activity("Spa Treatment", "wellness", 100, 2, 1, False),
            Activity("Meditation Retreat", "wellness", 60, 3, 2, False),

            # Nightlife activities
            Activity("Live Music Venue", "nightlife", 40, 3, 6, False),
            Activity("Bar Hopping", "nightlife", 50, 4, 7, False),
            Activity("Cultural Show", "nightlife", 45, 2, 4, False),
        ]

    def generate_optimized_itinerary(self, user_profile: UserProfile, destination: str,
                                   days: int, start_date: datetime) -> Dict:
        """
        Generate optimized itinerary using multi-objective optimization

        Objectives:
        1. Interest alignment (maximize)
        2. Budget adherence (minimize deviation)
        3. Energy balance (maintain sustainable levels)
        4. Time efficiency (minimize wasted time)
        5. Variety (avoid repetition)
        """

        # Filter activities based on user interests and constraints
        candidate_activities = self._filter_activities(user_profile)

        # Apply learned preferences
        scored_activities = self._score_activities(candidate_activities, user_profile)

        # Generate day-by-day itinerary
        itinerary = {}
        remaining_budget = user_profile.total_budget
        daily_budget = min(user_profile.daily_spend_limit, remaining_budget / days)

        current_energy = 5.0  # Start with moderate energy
        used_activities = set()

        for day in range(days):
            day_date = (start_date + timedelta(days=day)).strftime("%Y-%m-%d")

            # Get weather for the day (simulated)
            weather = self._get_weather_forecast(destination, day_date)

            # Select activities for the day
            day_activities = self._optimize_day_schedule(
                scored_activities, daily_budget, current_energy,
                user_profile.energy_profile, weather, used_activities
            )

            itinerary[day_date] = day_activities
            used_activities.update([act.name for act in day_activities])

            # Update remaining budget and energy
            day_cost = sum(act.cost for act in day_activities)
            remaining_budget -= day_cost

            # Adjust energy based on activities
            energy_change = sum(act.energy_level - 5 for act in day_activities) / len(day_activities)
            current_energy = max(1, min(10, current_energy + energy_change * 0.5))

        return {
            'itinerary': itinerary,
            'total_cost': user_profile.total_budget - remaining_budget,
            'optimization_metrics': {
                'budget_utilization': (user_profile.total_budget - remaining_budget) / user_profile.total_budget,
                'interest_satisfaction': self._calculate_interest_satisfaction(itinerary, user_profile),
                'energy_balance': self._calculate_energy_balance(itinerary)
            }
        }

    def _filter_activities(self, user_profile: UserProfile) -> List[Activity]:
        """Filter activities based on user constraints"""
        filtered = []

        for activity in self.activities_db:
            # Check interests
            if activity.category not in user_profile.interests:
                continue

            # Check budget constraints
            if activity.cost > user_profile.daily_spend_limit * 1.5:  # Allow some flexibility
                continue

            # Check mobility constraints
            if user_profile.constraints['mobility'] == 'limited' and activity.energy_level > 7:
                continue
            if user_profile.constraints['mobility'] == 'wheelchair' and activity.energy_level > 5:
                continue

            # Check fear factors
            if 'heights' in user_profile.constraints['fear_factors'] and 'climbing' in activity.name.lower():
                continue
            if 'water' in user_profile.constraints['fear_factors'] and 'diving' in activity.name.lower():
                continue

            filtered.append(activity)

        return filtered

    def _score_activities(self, activities: List[Activity], user_profile: UserProfile) -> List[Tuple[Activity, float]]:
        """Score activities based on multiple factors"""
        scored = []

        for activity in activities:
            score = 0.0

            # Interest alignment (40%)
            if activity.category in user_profile.interests:
                score += 40

            # Learned preferences (30%)
            preference_score = user_profile.get_preference_score(activity.name)
            score += 30 * preference_score

            # Past ratings (20%)
            rating_score = user_profile.get_average_rating(activity.name) / 10.0
            score += 20 * rating_score

            # Energy compatibility (10%)
            energy_compat = 1 - abs(activity.energy_level - user_profile.energy_profile['activity_intensity']) / 10.0
            score += 10 * energy_compat

            scored.append((activity, score))

        return sorted(scored, key=lambda x: x[1], reverse=True)

    def _optimize_day_schedule(self, scored_activities: List[Tuple[Activity, float]],
                             daily_budget: float, current_energy: float,
                             energy_profile: Dict, weather: str,
                             used_activities: set) -> List[Activity]:
        """Optimize activity selection for a single day"""

        # Adjust for weather
        available_activities = []
        for activity, score in scored_activities:
            if activity.weather_dependent and weather in ['rainy', 'stormy']:
                if activity.indoor_alternative:
                    # Find indoor alternative
                    alt_activity = next((a for a, _ in scored_activities if a.name == activity.indoor_alternative), None)
                    if alt_activity:
                        available_activities.append((alt_activity, score * 0.9))  # Slight penalty
                continue
            elif activity.name not in used_activities:
                available_activities.append((activity, score))

        # Select 2-4 activities based on energy and budget
        max_activities = 2 if current_energy < 4 else 4
        selected = []
        total_cost = 0

        for activity, score in available_activities[:10]:  # Consider top 10
            if len(selected) >= max_activities:
                break
            if total_cost + activity.cost <= daily_budget:
                selected.append(activity)
                total_cost += activity.cost

        # Ensure minimum 2 activities if possible
        if len(selected) < 2 and len(available_activities) >= 2:
            remaining = [a for a, s in available_activities if a not in selected][:2-len(selected)]
            selected.extend(remaining)

        return selected

    def _get_weather_forecast(self, destination: str, date: str) -> str:
        """Get weather forecast (simplified)"""
        # In real implementation, this would call a weather API
        return random.choice(['sunny', 'cloudy', 'rainy'])

    def _calculate_interest_satisfaction(self, itinerary: Dict, user_profile: UserProfile) -> float:
        """Calculate how well the itinerary matches user interests"""
        total_activities = 0
        interest_matches = 0

        for day_activities in itinerary.values():
            for activity in day_activities:
                total_activities += 1
                if activity.category in user_profile.interests:
                    interest_matches += 1

        return interest_matches / total_activities if total_activities > 0 else 0

    def _calculate_energy_balance(self, itinerary: Dict) -> float:
        """Calculate energy balance across the itinerary"""
        energy_levels = []
        for day_activities in itinerary.values():
            day_energy = sum(act.energy_level for act in day_activities) / len(day_activities)
            energy_levels.append(day_energy)

        # Calculate variance (lower variance = better balance)
        if len(energy_levels) <= 1:
            return 1.0

        mean_energy = sum(energy_levels) / len(energy_levels)
        variance = sum((e - mean_energy) ** 2 for e in energy_levels) / len(energy_levels)

        # Convert to 0-1 scale (lower variance = higher score)
        return 1 / (1 + variance)