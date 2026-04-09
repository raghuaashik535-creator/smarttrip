from .data import data_manager
from typing import Dict, List
from .planner import Activity

class AdaptationEngine:
    """Real-time adaptation engine for dynamic itinerary adjustments"""

    def __init__(self):
        self.adaptation_log = []

    def adapt(self, itinerary: Dict[str, List[Activity]], destination: str) -> Dict[str, List[Activity]]:
        """
        Adapt itinerary based on real-time conditions

        Checks for:
        - Weather changes
        - Transport disruptions
        - Local events
        - User energy levels
        - Budget constraints
        """

        adapted_itinerary = {}
        adaptations_made = []

        for date, activities in itinerary.items():
            adapted_activities = activities.copy()

            # Check weather conditions
            weather = data_manager.get_weather(destination, date)
            if weather['condition'] in ['rainy', 'stormy']:
                adapted_activities, weather_adaptations = self._adapt_for_weather(
                    adapted_activities, weather, date
                )
                adaptations_made.extend(weather_adaptations)

            # Check transport status
            transport = data_manager.get_transport_status(destination)
            if transport['status'] != 'on_time':
                adapted_activities, transport_adaptations = self._adapt_for_transport(
                    adapted_activities, transport, date
                )
                adaptations_made.extend(transport_adaptations)

            # Check for local events
            events = data_manager.get_local_events(destination, date)
            if events:
                adapted_activities, event_adaptations = self._incorporate_events(
                    adapted_activities, events, date
                )
                adaptations_made.extend(event_adaptations)

            # Optimize energy distribution
            adapted_activities, energy_adaptations = self._optimize_energy_distribution(
                adapted_activities, date
            )
            adaptations_made.extend(energy_adaptations)

            adapted_itinerary[date] = adapted_activities

        # Log adaptations
        if adaptations_made:
            self.adaptation_log.append({
                'timestamp': date,
                'destination': destination,
                'adaptations': adaptations_made
            })

        return adapted_itinerary

    def _adapt_for_weather(self, activities: List[Activity], weather: Dict, date: str) -> tuple:
        """Adapt activities based on weather conditions"""
        adapted = activities.copy()
        adaptations = []

        for i, activity in enumerate(adapted):
            if activity.weather_dependent and weather['condition'] in ['rainy', 'stormy']:
                if activity.indoor_alternative:
                    # Replace with indoor alternative
                    alternative_activity = self._find_indoor_alternative(activity)
                    if alternative_activity:
                        adapted[i] = alternative_activity
                        adaptations.append({
                            'type': 'weather_adaptation',
                            'date': date,
                            'original': activity.name,
                            'replacement': alternative_activity.name,
                            'reason': f"Weather: {weather['condition']}"
                        })
                else:
                    # Remove weather-dependent activity
                    adapted.pop(i)
                    adaptations.append({
                        'type': 'weather_cancellation',
                        'date': date,
                        'activity': activity.name,
                        'reason': f"Weather: {weather['condition']}"
                    })

        return adapted, adaptations

    def _adapt_for_transport(self, activities: List[Activity], transport: Dict, date: str) -> tuple:
        """Adapt activities based on transport status"""
        adapted = activities.copy()
        adaptations = []

        if transport['status'] == 'delayed' and transport['delay_minutes'] > 30:
            # Reduce number of activities if transport is significantly delayed
            if len(adapted) > 2:
                removed = adapted.pop()
                adaptations.append({
                    'type': 'transport_delay',
                    'date': date,
                    'removed_activity': removed.name,
                    'reason': f"Transport delay: {transport['delay_minutes']} minutes"
                })

        elif transport['status'] == 'cancelled':
            # Suggest alternative transport or local activities
            adaptations.append({
                'type': 'transport_cancellation',
                'date': date,
                'reason': 'Transport cancelled - consider local alternatives'
            })

        return adapted, adaptations

    def _incorporate_events(self, activities: List[Activity], events: List[Dict], date: str) -> tuple:
        """Incorporate local events into the itinerary"""
        adapted = activities.copy()
        adaptations = []

        # Add high-rated events that fit the schedule
        suitable_events = [e for e in events if e['rating'] >= 4.0 and e['cost'] <= 50]

        for event in suitable_events[:2]:  # Add up to 2 events
            # Create activity from event
            event_activity = Activity(
                name=event['name'],
                category=event['type'],
                cost=event['cost'],
                duration_hours=event['duration_hours'],
                energy_level=5,  # Assume moderate energy
                weather_dependent=False
            )
            adapted.append(event_activity)
            adaptations.append({
                'type': 'event_addition',
                'date': date,
                'activity': event['name'],
                'reason': f"Local event (rating: {event['rating']})"
            })

        return adapted, adaptations

    def _optimize_energy_distribution(self, activities: List[Activity], date: str) -> tuple:
        """Optimize activity order for better energy distribution"""
        adapted = activities.copy()
        adaptations = []

        if len(adapted) > 1:
            # Sort by energy level (lower energy activities first)
            original_order = [a.name for a in adapted]
            adapted.sort(key=lambda x: x.energy_level)

            new_order = [a.name for a in adapted]
            if original_order != new_order:
                adaptations.append({
                    'type': 'energy_optimization',
                    'date': date,
                    'reason': 'Reordered activities for better energy distribution'
                })

        return adapted, adaptations

    def _find_indoor_alternative(self, activity: Activity) -> Activity:
        """Find an indoor alternative for a weather-dependent activity"""
        # This would ideally search the activity database
        # For now, create a simple indoor alternative
        indoor_alternatives = {
            'Hiking': Activity("Mountain Museum", "culture", 25, 2, 3, False),
            'Beach Day': Activity("Aquarium Visit", "culture", 30, 2, 3, False),
            'Scuba Diving': Activity("Marine Life Center", "culture", 20, 1.5, 3, False),
            'National Park Visit': Activity("Botanical Garden", "nature", 15, 2, 4, False),
            'Wildlife Safari': Activity("Wildlife Center", "culture", 25, 2, 3, False)
        }

        return indoor_alternatives.get(activity.name)

    def get_adaptation_history(self) -> List[Dict]:
        """Get the history of adaptations made"""
        return self.adaptation_log

    def suggest_alternatives(self, original_activity: Activity, constraints: Dict) -> List[Activity]:
        """Suggest alternative activities based on constraints"""
        alternatives = []

        # This would search the activity database for alternatives
        # For now, return some generic alternatives
        if 'weather' in constraints:
            alternatives.extend([
                Activity("Museum Visit", "culture", 20, 2, 3, False),
                Activity("Shopping Mall", "shopping", 10, 3, 4, False),
                Activity("Spa Treatment", "wellness", 60, 1.5, 2, False)
            ])

        if 'transport' in constraints:
            alternatives.extend([
                Activity("Local Market", "culture", 5, 2, 4, False),
                Activity("City Walking Tour", "culture", 15, 3, 5, False),
                Activity("Café Hopping", "food", 25, 4, 4, False)
            ])

        return alternatives[:3]  # Return top 3 alternatives