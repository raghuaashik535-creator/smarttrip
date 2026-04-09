import random
from typing import Dict, List
from datetime import datetime, timedelta

class DataManager:
    """Centralized data management for real-time travel information"""

    def __init__(self):
        self.weather_cache = {}
        self.transport_cache = {}
        self.events_cache = {}

    def get_weather(self, city: str, date: str = None) -> Dict:
        """Get weather information for a city"""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")

        cache_key = f"{city}_{date}"
        if cache_key in self.weather_cache:
            return self.weather_cache[cache_key]

        # Simulate weather API call
        weather_conditions = ['sunny', 'partly_cloudy', 'cloudy', 'rainy', 'stormy']
        temperatures = {
            'sunny': (25, 35),
            'partly_cloudy': (20, 30),
            'cloudy': (15, 25),
            'rainy': (10, 20),
            'stormy': (5, 15)
        }

        condition = random.choice(weather_conditions)
        temp_range = temperatures[condition]
        temperature = random.randint(temp_range[0], temp_range[1])

        weather_data = {
            'condition': condition,
            'temperature': temperature,
            'humidity': random.randint(30, 90),
            'precipitation_chance': 0 if condition == 'sunny' else random.randint(10, 80)
        }

        self.weather_cache[cache_key] = weather_data
        return weather_data

    def get_transport_status(self, city: str, transport_type: str = 'general') -> Dict:
        """Get transport status information"""
        cache_key = f"{city}_{transport_type}"
        if cache_key in self.transport_cache:
            return self.transport_cache[cache_key]

        # Simulate transport API call
        statuses = ['on_time', 'delayed', 'cancelled', 'rescheduled']
        delays = [0, 15, 30, 60, 120]  # minutes

        status = random.choices(statuses, weights=[0.7, 0.2, 0.05, 0.05])[0]
        delay_minutes = random.choice(delays) if status == 'delayed' else 0

        transport_data = {
            'status': status,
            'delay_minutes': delay_minutes,
            'next_departure': datetime.now() + timedelta(minutes=random.randint(0, 60)),
            'alternative_available': random.choice([True, False]) if status != 'on_time' else False
        }

        self.transport_cache[cache_key] = transport_data
        return transport_data

    def get_local_events(self, city: str, date: str = None) -> List[Dict]:
        """Get local events and activities"""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")

        cache_key = f"{city}_{date}"
        if cache_key in self.events_cache:
            return self.events_cache[cache_key]

        # Simulate events API call
        event_types = [
            {'type': 'cultural', 'events': ['Art Exhibition', 'Museum Special Display', 'Cultural Festival', 'Traditional Dance Show']},
            {'type': 'food', 'events': ['Food Festival', 'Street Food Market', 'Wine Tasting', 'Cooking Workshop']},
            {'type': 'music', 'events': ['Live Music Concert', 'Jazz Night', 'Local Band Performance', 'Open Mic']},
            {'type': 'sports', 'events': ['Local Sports Match', 'Marathon', 'Yoga in the Park', 'Cycling Tour']},
            {'type': 'nature', 'events': ['Bird Watching Tour', 'Nature Walk', 'Sunset Viewing', 'Photography Workshop']}
        ]

        events = []
        num_events = random.randint(1, 4)

        for _ in range(num_events):
            event_category = random.choice(event_types)
            event_name = random.choice(event_category['events'])
            event_time = datetime.now() + timedelta(hours=random.randint(1, 12))

            events.append({
                'name': event_name,
                'type': event_category['type'],
                'time': event_time.strftime("%H:%M"),
                'duration_hours': random.randint(1, 4),
                'cost': random.randint(0, 100),
                'rating': round(random.uniform(3.5, 5.0), 1)
            })

        self.events_cache[cache_key] = events
        return events

    def get_destination_info(self, destination: str) -> Dict:
        """Get comprehensive destination information"""
        # This would typically call multiple APIs
        return {
            'name': destination,
            'country': self._get_country_for_city(destination),
            'best_time_to_visit': self._get_best_visit_time(destination),
            'average_cost_per_day': random.randint(50, 300),
            'safety_rating': round(random.uniform(3.0, 5.0), 1),
            'attractions': self._get_top_attractions(destination),
            'local_currency': self._get_currency(destination),
            'languages': ['English', 'Local Language'],
            'timezone': self._get_timezone(destination)
        }

    def _get_country_for_city(self, city: str) -> str:
        """Simple city to country mapping"""
        city_countries = {
            'paris': 'France',
            'tokyo': 'Japan',
            'bali': 'Indonesia',
            'new york': 'USA',
            'london': 'UK',
            'rome': 'Italy',
            'kyoto': 'Japan',
            'amsterdam': 'Netherlands',
            'sydney': 'Australia',
            'rio': 'Brazil'
        }
        return city_countries.get(city.lower(), 'Unknown')

    def _get_best_visit_time(self, destination: str) -> str:
        """Get best time to visit"""
        seasons = ['Spring (March-May)', 'Summer (June-August)', 'Fall (September-November)', 'Winter (December-February)']
        return random.choice(seasons)

    def _get_top_attractions(self, destination: str) -> List[str]:
        """Get top attractions for destination"""
        attractions_db = {
            'paris': ['Eiffel Tower', 'Louvre Museum', 'Notre-Dame Cathedral', 'Champs-Élysées'],
            'tokyo': ['Senso-ji Temple', 'Shibuya Crossing', 'Tokyo Skytree', 'Meiji Shrine'],
            'bali': ['Ubud Rice Terraces', 'Tanah Lot Temple', 'Mount Batur', 'Sacred Monkey Forest'],
            'kyoto': ['Fushimi Inari Shrine', 'Kiyomizu-dera', 'Arashiyama Bamboo Grove', 'Nijo Castle']
        }
        return attractions_db.get(destination.lower(), ['Local Market', 'City Center', 'Nearby Nature', 'Cultural Site'])

    def _get_currency(self, destination: str) -> str:
        """Get local currency"""
        currencies = ['USD', 'EUR', 'JPY', 'GBP', 'IDR', 'AUD', 'BRL']
        return random.choice(currencies)

    def _get_timezone(self, destination: str) -> str:
        """Get timezone"""
        timezones = ['UTC+0', 'UTC+1', 'UTC+2', 'UTC+8', 'UTC+9', 'UTC-5', 'UTC-3']
        return random.choice(timezones)

# Global instance for backward compatibility
data_manager = DataManager()

def get_weather(city):
    return data_manager.get_weather(city)['condition']

def get_transport_status():
    return data_manager.get_transport_status('general')['status']

def get_local_events():
    events = data_manager.get_local_events('general')
    return [event['name'] for event in events]