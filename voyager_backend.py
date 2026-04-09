"""
Voyager AI Travel Planning Backend System

This module provides intelligent travel itinerary generation with real-time adaptation
based on user preferences, budget, and dynamic conditions.
"""

import json
import random
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from enum import Enum

class TravelStyle(Enum):
    LUXURY = "luxury"
    BUDGET = "budget"
    ADVENTURE = "adventure"
    CULTURAL = "cultural"
    RELAXED = "relaxed"

class ActivityPace(Enum):
    SLOW = "slow"
    MODERATE = "moderate"
    FAST = "fast"

class TravelerType(Enum):
    SOLO = "solo"
    COUPLE = "couple"
    FAMILY = "family"
    GROUP = "group"

class EnergyLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

@dataclass
class Activity:
    time: str  # morning, afternoon, evening, night
    title: str
    description: str
    location: str
    cost: float
    travel_time: str
    category: str
    energy_required: str
    weather_dependent: bool = False
    indoor_alternative: Optional[str] = None

@dataclass
class DayItinerary:
    day: int
    activities: List[Activity]
    total_cost: float
    estimated_travel_time: str

@dataclass
class VoyagerItinerary:
    destination: str
    total_estimated_cost: float
    days: List[DayItinerary]
    recommendations: List[str]
    alerts: List[str]
    alternative_plans: List[Dict[str, Any]]

class VoyagerBackend:
    """Intelligent travel planning backend for Voyager platform"""

    def __init__(self):
        self.activity_database = self._load_activity_database()
        self.weather_cache = {}
        self.transport_cache = {}

    def _load_activity_database(self) -> Dict[str, List[Dict]]:
        """Load comprehensive activity database for different destinations"""
        return {
            "paris": {
                "cultural": [
                    {"title": "Louvre Museum", "description": "World's largest art museum", "cost": 17, "duration": 3, "energy": "medium"},
                    {"title": "Eiffel Tower Visit", "description": "Iconic iron lattice tower", "cost": 18, "duration": 2, "energy": "medium"},
                    {"title": "Notre-Dame Cathedral", "description": "Medieval Catholic cathedral", "cost": 0, "duration": 1, "energy": "low"},
                    {"title": "Montmartre District", "description": "Artistic hilltop neighborhood", "cost": 0, "duration": 2, "energy": "medium"}
                ],
                "food": [
                    {"title": "Baguette & Croissant Tour", "description": "Local bakery experience", "cost": 15, "duration": 1, "energy": "low"},
                    {"title": "Seine River Cruise Dinner", "description": "Romantic dinner cruise", "cost": 85, "duration": 2, "energy": "low"},
                    {"title": "Montmartre Creperie", "description": "Traditional French crepes", "cost": 25, "duration": 1, "energy": "low"}
                ],
                "nature": [
                    {"title": "Jardin du Luxembourg", "description": "Beautiful French garden", "cost": 0, "duration": 2, "energy": "low"},
                    {"title": "Seine River Walk", "description": "Scenic riverside promenade", "cost": 0, "duration": 1.5, "energy": "medium"}
                ],
                "nightlife": [
                    {"title": "Latin Quarter Bars", "description": "Historic student district nightlife", "cost": 30, "duration": 3, "energy": "high"},
                    {"title": "Moulin Rouge Show", "description": "Famous cabaret performance", "cost": 120, "duration": 2, "energy": "medium"}
                ]
            },
            "tokyo": {
                "cultural": [
                    {"title": "Senso-ji Temple", "description": "Tokyo's oldest temple", "cost": 0, "duration": 1.5, "energy": "medium"},
                    {"title": "Meiji Shrine", "description": "Shinto shrine in forest", "cost": 0, "duration": 1, "energy": "low"},
                    {"title": "Tokyo Skytree", "description": "Broadcasting tower with views", "cost": 25, "duration": 2, "energy": "medium"}
                ],
                "food": [
                    {"title": "Tsukiji Fish Market", "description": "Fresh seafood market", "cost": 20, "duration": 2, "energy": "medium"},
                    {"title": "Sushi Making Class", "description": "Learn to make sushi", "cost": 60, "duration": 2, "energy": "medium"},
                    {"title": "Ramen Street", "description": "Famous ramen district", "cost": 15, "duration": 1, "energy": "low"}
                ],
                "nature": [
                    {"title": "Shinjuku Gyoen Park", "description": "Large metropolitan park", "cost": 0, "duration": 2, "energy": "medium"},
                    {"title": "Mount Takao Hiking", "description": "Mountain hiking trail", "cost": 5, "duration": 4, "energy": "high"}
                ],
                "nightlife": [
                    {"title": "Shibuya Crossing", "description": "World's busiest pedestrian crossing", "cost": 0, "duration": 1, "energy": "medium"},
                    {"title": "Roppongi Nightlife", "description": "Tokyo's entertainment district", "cost": 40, "duration": 3, "energy": "high"}
                ]
            },
            "bali": {
                "cultural": [
                    {"title": "Uluwatu Temple", "description": "Cliff-top sea temple", "cost": 15, "duration": 2, "energy": "medium"},
                    {"title": "Tanah Lot Temple", "description": "Iconic Balinese temple", "cost": 20, "duration": 1.5, "energy": "medium"}
                ],
                "food": [
                    {"title": "Warung Local Eatery", "description": "Traditional Balinese warung", "cost": 10, "duration": 1, "energy": "low"},
                    {"title": "Cooking Class", "description": "Learn Balinese cuisine", "cost": 45, "duration": 3, "energy": "medium"}
                ],
                "nature": [
                    {"title": "Rice Terrace Trek", "description": "Beautiful terraced landscapes", "cost": 25, "duration": 4, "energy": "high"},
                    {"title": "Beach Relaxation", "description": "White sand beach time", "cost": 0, "duration": 3, "energy": "low"}
                ],
                "nightlife": [
                    {"title": "Beach Club Party", "description": "Oceanfront nightlife", "cost": 35, "duration": 3, "energy": "high"},
                    {"title": "Traditional Dance Show", "description": "Cultural performance", "cost": 20, "duration": 1.5, "energy": "low"}
                ]
            }
        }

    def generate_itinerary(self,
                          destination: str,
                          days: int,
                          budget: float,
                          travel_style: TravelStyle,
                          interests: List[str],
                          travelers: TravelerType,
                          start_date: str,
                          activity_pace: ActivityPace,
                          dietary_preferences: List[str],
                          accessibility_needs: List[str],
                          current_weather: Optional[Dict] = None,
                          transport_delays: Optional[Dict] = None,
                          user_energy: EnergyLevel = EnergyLevel.MEDIUM) -> VoyagerItinerary:
        """
        Generate a personalized travel itinerary based on user inputs and real-time conditions
        """

        # Initialize itinerary
        itinerary = VoyagerItinerary(
            destination=destination,
            total_estimated_cost=0,
            days=[],
            recommendations=[],
            alerts=[],
            alternative_plans=[]
        )

        # Get destination activities
        dest_activities = self.activity_database.get(destination.lower(), {})
        if not dest_activities:
            itinerary.alerts.append(f"No activities found for destination: {destination}")
            return itinerary

        # Calculate daily budget
        daily_budget = budget / days
        remaining_budget = budget

        # Generate day-by-day itinerary
        for day in range(1, days + 1):
            day_activities = self._generate_day_activities(
                destination, dest_activities, interests, activity_pace, user_energy,
                dietary_preferences, accessibility_needs, daily_budget,
                current_weather, transport_delays, day
            )

            # Calculate day cost
            day_cost = sum(activity.cost for activity in day_activities)
            remaining_budget -= day_cost

            # Create day itinerary
            day_itinerary = DayItinerary(
                day=day,
                activities=day_activities,
                total_cost=day_cost,
                estimated_travel_time=self._calculate_travel_time(day_activities)
            )

            itinerary.days.append(day_itinerary)
            itinerary.total_estimated_cost += day_cost

            # Budget check
            if remaining_budget < 0:
                itinerary.alerts.append(f"Budget exceeded on day {day}. Consider budget alternatives.")

        # Generate recommendations
        itinerary.recommendations = self._generate_recommendations(
            destination, interests, travel_style, travelers
        )

        # Generate alternative plans
        itinerary.alternative_plans = self._generate_alternative_plans(
            destination, days, budget, interests
        )

        # Add real-time alerts
        itinerary.alerts.extend(self._generate_real_time_alerts(
            current_weather, transport_delays, user_energy
        ))

        return itinerary

    def _generate_day_activities(self,
                               destination: str,
                               dest_activities: Dict,
                               interests: List[str],
                               activity_pace: ActivityPace,
                               user_energy: EnergyLevel,
                               dietary_preferences: List[str],
                               accessibility_needs: List[str],
                               daily_budget: float,
                               weather: Optional[Dict],
                               transport_delays: Optional[Dict],
                               day: int) -> List[Activity]:

        activities = []
        time_slots = ["morning", "afternoon", "evening", "night"]

        # Adjust activity count based on pace and energy
        max_activities = {
            (ActivityPace.SLOW, EnergyLevel.LOW): 2,
            (ActivityPace.SLOW, EnergyLevel.MEDIUM): 3,
            (ActivityPace.SLOW, EnergyLevel.HIGH): 3,
            (ActivityPace.MODERATE, EnergyLevel.LOW): 3,
            (ActivityPace.MODERATE, EnergyLevel.MEDIUM): 4,
            (ActivityPace.MODERATE, EnergyLevel.HIGH): 4,
            (ActivityPace.FAST, EnergyLevel.LOW): 3,
            (ActivityPace.FAST, EnergyLevel.MEDIUM): 4,
            (ActivityPace.FAST, EnergyLevel.HIGH): 5
        }

        target_activities = max_activities.get((activity_pace, user_energy), 3)

        # Select activities based on interests
        selected_activities = []
        for interest in interests:
            if interest in dest_activities:
                candidates = dest_activities[interest].copy()
                random.shuffle(candidates)

                # Filter by budget and accessibility
                affordable_candidates = [
                    act for act in candidates
                    if act["cost"] <= daily_budget / target_activities
                ]

                if affordable_candidates:
                    selected_activities.extend(affordable_candidates[:2])  # Max 2 per interest

        # Ensure diversity and balance
        selected_activities = self._balance_activities(selected_activities, target_activities)

        # Assign to time slots
        for i, activity_data in enumerate(selected_activities):
            if i >= len(time_slots):
                break

            time_slot = time_slots[i]

            # Check weather adaptation
            if weather and weather.get('condition') in ['rain', 'storm'] and activity_data.get('weather_dependent', False):
                activity_data = self._find_indoor_alternative(activity_data, dest_activities)

            activity = Activity(
                time=time_slot,
                title=activity_data["title"],
                description=activity_data["description"],
                location=f"{self._get_location_for_activity(activity_data['title'], destination)}",
                cost=activity_data["cost"],
                travel_time=self._estimate_travel_time(i),
                category=activity_data.get("category", "general"),
                energy_required=activity_data["energy"]
            )

            activities.append(activity)

        return activities

    def _balance_activities(self, activities: List[Dict], target_count: int) -> List[Dict]:
        """Ensure balanced mix of activity types"""
        if len(activities) <= target_count:
            return activities

        # Prioritize diversity
        categories = {}
        balanced = []

        for activity in activities:
            category = activity.get("category", "general")
            if category not in categories or categories[category] < 2:
                balanced.append(activity)
                categories[category] = categories.get(category, 0) + 1

                if len(balanced) >= target_count:
                    break

        return balanced

    def _find_indoor_alternative(self, outdoor_activity: Dict, dest_activities: Dict) -> Dict:
        """Find indoor alternative for weather-dependent activities"""
        # Simple mapping for common outdoor activities
        indoor_alternatives = {
            "beach": {"title": "Local Museum", "description": "Explore local history and culture", "cost": 15, "duration": 2, "energy": "low"},
            "hiking": {"title": "Art Gallery", "description": "View local artwork and exhibits", "cost": 10, "duration": 1.5, "energy": "low"},
            "park": {"title": "Shopping Mall", "description": "Local shopping and dining", "cost": 0, "duration": 2, "energy": "medium"}
        }

        for key, alt in indoor_alternatives.items():
            if key.lower() in outdoor_activity["title"].lower():
                return alt

        return outdoor_activity  # Return original if no alternative found

    def _calculate_travel_time(self, activities: List[Activity]) -> str:
        """Estimate total travel time for a day"""
        # Simple estimation based on number of activities
        base_travel = len(activities) * 15  # 15 minutes between activities
        return f"{base_travel} minutes"

    def _estimate_travel_time(self, activity_index: int) -> str:
        """Estimate travel time to an activity"""
        travel_times = ["5 minutes", "10 minutes", "15 minutes", "20 minutes"]
        return travel_times[min(activity_index, len(travel_times) - 1)]

    def _get_location_for_activity(self, title: str, destination: str) -> str:
        """Get location string for activity"""
        return f"{title} area, {destination}"

    def _generate_recommendations(self,
                                destination: str,
                                interests: List[str],
                                travel_style: TravelStyle,
                                travelers: TravelerType) -> List[str]:

        recommendations = []

        # Style-based recommendations
        if travel_style == TravelStyle.LUXURY:
            recommendations.append("Book premium experiences and private tours")
        elif travel_style == TravelStyle.BUDGET:
            recommendations.append("Use public transport and local eateries")
        elif travel_style == TravelStyle.ADVENTURE:
            recommendations.append("Pack comfortable shoes and weather-appropriate clothing")

        # Traveler-based recommendations
        if travelers == TravelerType.FAMILY:
            recommendations.append("Look for family-friendly activities and kid discounts")
        elif travelers == TravelerType.SOLO:
            recommendations.append("Consider joining group tours for social interaction")

        # Interest-based recommendations
        if "food" in interests:
            recommendations.append("Try street food from local vendors for authentic flavors")
        if "culture" in interests:
            recommendations.append("Visit during off-peak hours to avoid crowds")
        if "nature" in interests:
            recommendations.append("Check weather forecasts and pack accordingly")

        # General recommendations
        recommendations.extend([
            f"Download offline maps for {destination}",
            "Stay hydrated and wear comfortable shoes",
            "Keep some cash for small purchases",
            "Respect local customs and dress codes"
        ])

        return recommendations

    def _generate_alternative_plans(self,
                                  destination: str,
                                  days: int,
                                  budget: float,
                                  interests: List[str]) -> List[Dict[str, Any]]:

        alternatives = []

        # Budget alternative
        budget_alt = {
            "type": "budget_conscious",
            "description": "Reduced-cost version with more local experiences",
            "adjustments": ["Replace paid attractions with free alternatives", "Use public transport", "Eat at local markets"],
            "estimated_savings": budget * 0.2
        }
        alternatives.append(budget_alt)

        # Relaxed alternative
        relaxed_alt = {
            "type": "relaxed_pace",
            "description": "Slower pace with more downtime",
            "adjustments": ["Reduce activities per day", "Add rest periods", "Focus on nearby attractions"],
            "estimated_savings": budget * 0.1
        }
        alternatives.append(relaxed_alt)

        # Cultural deep-dive alternative
        if "culture" in interests:
            cultural_alt = {
                "type": "cultural_focus",
                "description": "Emphasis on cultural experiences and local interactions",
                "adjustments": ["More time at cultural sites", "Include local workshops", "Traditional dining experiences"],
                "estimated_savings": 0
            }
            alternatives.append(cultural_alt)

        return alternatives

    def _generate_real_time_alerts(self,
                                 weather: Optional[Dict],
                                 transport_delays: Optional[Dict],
                                 user_energy: EnergyLevel) -> List[str]:

        alerts = []

        if weather:
            if weather.get('condition') in ['rain', 'storm']:
                alerts.append("Weather alert: Indoor alternatives suggested for outdoor activities")
            if weather.get('temperature', 20) > 30:
                alerts.append("Heat alert: Stay hydrated and schedule indoor activities during peak heat")

        if transport_delays:
            if transport_delays.get('delay_minutes', 0) > 30:
                alerts.append(f"Transport delay: {transport_delays['delay_minutes']} minute delay detected")

        if user_energy == EnergyLevel.LOW:
            alerts.append("Low energy detected: Consider reducing activity intensity today")

        return alerts

    def adapt_itinerary(self,
                       original_itinerary: VoyagerItinerary,
                       new_weather: Dict,
                       new_transport: Dict,
                       new_energy: EnergyLevel) -> VoyagerItinerary:
        """
        Adapt existing itinerary based on new real-time conditions
        """
        # Create a copy for adaptation
        adapted = VoyagerItinerary(
            destination=original_itinerary.destination,
            total_estimated_cost=original_itinerary.total_estimated_cost,
            days=[],
            recommendations=original_itinerary.recommendations.copy(),
            alerts=[],
            alternative_plans=original_itinerary.alternative_plans.copy()
        )

        # Adapt each day
        for day in original_itinerary.days:
            adapted_activities = []

            for activity in day.activities:
                # Weather adaptation
                if new_weather.get('condition') in ['rain', 'storm'] and activity.weather_dependent:
                    # Find indoor alternative
                    alt_title = activity.indoor_alternative or f"Indoor alternative for {activity.title}"
                    adapted_activity = Activity(
                        time=activity.time,
                        title=alt_title,
                        description=f"Indoor version of {activity.description}",
                        location=activity.location,
                        cost=max(activity.cost * 0.8, 5),  # Slight discount or minimum
                        travel_time=activity.travel_time,
                        category=activity.category,
                        energy_required="low"  # Indoor activities typically require less energy
                    )
                    adapted_activities.append(adapted_activity)
                    adapted.alerts.append(f"Weather adaptation: {activity.title} → {alt_title}")
                else:
                    adapted_activities.append(activity)

            # Energy-based adaptation
            if new_energy == EnergyLevel.LOW and len(adapted_activities) > 2:
                # Remove one activity for low energy
                removed = adapted_activities.pop()
                adapted.alerts.append(f"Energy adaptation: Removed {removed.title} due to low energy")

            adapted_day = DayItinerary(
                day=day.day,
                activities=adapted_activities,
                total_cost=sum(act.cost for act in adapted_activities),
                estimated_travel_time=day.estimated_travel_time
            )
            adapted.days.append(adapted_day)

        # Recalculate total cost
        adapted.total_estimated_cost = sum(day.total_cost for day in adapted.days)

        # Add real-time alerts
        adapted.alerts.extend(self._generate_real_time_alerts(new_weather, new_transport, new_energy))

        return adapted

# Example usage and testing
def create_sample_itinerary():
    """Create a sample itinerary for demonstration"""
    backend = VoyagerBackend()

    itinerary = backend.generate_itinerary(
        destination="Paris",
        days=3,
        budget=500,
        travel_style=TravelStyle.CULTURAL,
        interests=["cultural", "food", "nature"],
        travelers=TravelerType.COUPLE,
        start_date="2024-06-15",
        activity_pace=ActivityPace.MODERATE,
        dietary_preferences=["non-veg"],
        accessibility_needs=[],
        current_weather={"condition": "sunny", "temperature": 22},
        user_energy=EnergyLevel.MEDIUM
    )

    return itinerary

def itinerary_to_json(itinerary: VoyagerItinerary) -> str:
    """Convert itinerary to JSON format"""
    def activity_to_dict(activity: Activity) -> Dict:
        return {
            "time": activity.time,
            "title": activity.title,
            "description": activity.description,
            "location": activity.location,
            "cost": f"${activity.cost:.2f}",
            "travel_time": activity.travel_time
        }

    def day_to_dict(day: DayItinerary) -> Dict:
        return {
            "day": day.day,
            "activities": [activity_to_dict(act) for act in day.activities]
        }

    result = {
        "destination": itinerary.destination,
        "total_estimated_cost": f"${itinerary.total_estimated_cost:.2f}",
        "days": [day_to_dict(day) for day in itinerary.days],
        "recommendations": itinerary.recommendations,
        "alerts": itinerary.alerts,
        "alternative_plans": itinerary.alternative_plans
    }

    return json.dumps(result, indent=2)

if __name__ == "__main__":
    # Generate sample itinerary
    sample_itinerary = create_sample_itinerary()
    json_output = itinerary_to_json(sample_itinerary)

    print("Sample Voyager Itinerary for Paris:")
    print(json_output)

    # Demonstrate adaptation
    print("\n" + "="*50)
    print("ADAPTATION EXAMPLE: Bad weather scenario")
    print("="*50)

    backend = VoyagerBackend()
    bad_weather = {"condition": "rain", "temperature": 15}
    low_energy = EnergyLevel.LOW

    adapted_itinerary = backend.adapt_itinerary(
        sample_itinerary, bad_weather, {}, low_energy
    )

    adapted_json = itinerary_to_json(adapted_itinerary)
    print("Adapted Itinerary (Rain + Low Energy):")
    print(adapted_json)