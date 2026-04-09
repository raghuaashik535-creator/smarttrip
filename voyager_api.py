"""
Voyager API - Flask REST API for the Voyager Travel Planning Backend

This provides REST endpoints for the Voyager travel planning system,
allowing integration with web frontends and mobile apps.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from voyager_backend import VoyagerBackend, TravelStyle, ActivityPace, TravelerType, EnergyLevel
from typing import Dict, Any

app = Flask(__name__)
CORS(app)  # Enable CORS for web frontend integration

# Initialize the backend
voyager_backend = VoyagerBackend()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "Voyager API"})

@app.route('/api/itinerary', methods=['POST'])
def generate_itinerary():
    """
    Generate a personalized travel itinerary

    Expected JSON payload:
    {
        "destination": "Paris",
        "days": 3,
        "budget": 500,
        "travel_style": "cultural",
        "interests": ["cultural", "food"],
        "travelers": "couple",
        "start_date": "2024-06-15",
        "activity_pace": "moderate",
        "dietary_preferences": ["non-veg"],
        "accessibility_needs": [],
        "current_weather": {"condition": "sunny", "temperature": 22},
        "transport_delays": {},
        "user_energy": "medium"
    }
    """
    try:
        data = request.get_json()

        # Validate required fields
        required_fields = ['destination', 'days', 'budget', 'travel_style',
                          'interests', 'travelers', 'start_date', 'activity_pace',
                          'dietary_preferences', 'accessibility_needs']

        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing required field: {field}"}), 400

        # Parse and validate inputs
        destination = data['destination']
        days = int(data['days'])
        budget = float(data['budget'])

        try:
            travel_style = TravelStyle(data['travel_style'])
        except ValueError:
            return jsonify({"error": f"Invalid travel_style. Must be one of: {[s.value for s in TravelStyle]}"}), 400

        interests = data['interests']
        travelers = TravelerType(data['travelers'])
        start_date = data['start_date']
        activity_pace = ActivityPace(data['activity_pace'])
        dietary_preferences = data['dietary_preferences']
        accessibility_needs = data['accessibility_needs']

        # Optional fields with defaults
        current_weather = data.get('current_weather')
        transport_delays = data.get('transport_delays', {})
        user_energy = EnergyLevel(data.get('user_energy', 'medium'))

        # Generate itinerary
        itinerary = voyager_backend.generate_itinerary(
            destination=destination,
            days=days,
            budget=budget,
            travel_style=travel_style,
            interests=interests,
            travelers=travelers,
            start_date=start_date,
            activity_pace=activity_pace,
            dietary_preferences=dietary_preferences,
            accessibility_needs=accessibility_needs,
            current_weather=current_weather,
            transport_delays=transport_delays,
            user_energy=user_energy
        )

        # Convert to JSON response
        response = itinerary_to_json_response(itinerary)

        return jsonify(response)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/itinerary/adapt', methods=['POST'])
def adapt_itinerary():
    """
    Adapt an existing itinerary based on new conditions

    Expected JSON payload:
    {
        "original_itinerary": {...},  // Full itinerary object
        "new_weather": {"condition": "rain", "temperature": 15},
        "new_transport": {},
        "new_energy": "low"
    }
    """
    try:
        data = request.get_json()

        # Parse inputs
        original_itinerary_data = data.get('original_itinerary')
        if not original_itinerary_data:
            return jsonify({"error": "Missing original_itinerary"}), 400

        # Convert JSON back to itinerary object (simplified)
        original_itinerary = json_to_itinerary(original_itinerary_data)

        new_weather = data.get('new_weather', {})
        new_transport = data.get('new_transport', {})
        new_energy = EnergyLevel(data.get('new_energy', 'medium'))

        # Adapt itinerary
        adapted_itinerary = voyager_backend.adapt_itinerary(
            original_itinerary, new_weather, new_transport, new_energy
        )

        # Convert to JSON response
        response = itinerary_to_json_response(adapted_itinerary)

        return jsonify(response)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/destinations', methods=['GET'])
def get_destinations():
    """Get list of supported destinations"""
    destinations = list(voyager_backend.activity_database.keys())
    return jsonify({"destinations": destinations})

@app.route('/api/destinations/<destination>/activities', methods=['GET'])
def get_destination_activities(destination: str):
    """Get activities for a specific destination"""
    activities = voyager_backend.activity_database.get(destination.lower(), {})
    return jsonify({"destination": destination, "activities": activities})

def itinerary_to_json_response(itinerary) -> Dict[str, Any]:
    """Convert itinerary object to JSON response format"""
    def activity_to_dict(activity):
        return {
            "time": activity.time,
            "title": activity.title,
            "description": activity.description,
            "location": activity.location,
            "cost": f"${activity.cost:.2f}",
            "travel_time": activity.travel_time
        }

    def day_to_dict(day):
        return {
            "day": day.day,
            "activities": [activity_to_dict(act) for act in day.activities]
        }

    return {
        "destination": itinerary.destination,
        "total_estimated_cost": f"${itinerary.total_estimated_cost:.2f}",
        "days": [day_to_dict(day) for day in itinerary.days],
        "recommendations": itinerary.recommendations,
        "alerts": itinerary.alerts,
        "alternative_plans": itinerary.alternative_plans
    }

def json_to_itinerary(data: Dict) -> Any:
    """Convert JSON data back to itinerary object (simplified)"""
    # This is a simplified conversion - in production, you'd want proper deserialization
    from voyager_backend import VoyagerItinerary, DayItinerary, Activity

    days = []
    for day_data in data.get('days', []):
        activities = []
        for act_data in day_data.get('activities', []):
            # Extract cost as float
            cost_str = act_data.get('cost', '$0.00')
            cost = float(cost_str.replace('$', ''))

            activity = Activity(
                time=act_data['time'],
                title=act_data['title'],
                description=act_data['description'],
                location=act_data['location'],
                cost=cost,
                travel_time=act_data['travel_time'],
                category="general",
                energy_required="medium"
            )
            activities.append(activity)

        day = DayItinerary(
            day=day_data['day'],
            activities=activities,
            total_cost=sum(act.cost for act in activities),
            estimated_travel_time="30 minutes"  # Default
        )
        days.append(day)

    # Extract total cost
    total_cost_str = data.get('total_estimated_cost', '$0.00')
    total_cost = float(total_cost_str.replace('$', ''))

    return VoyagerItinerary(
        destination=data['destination'],
        total_estimated_cost=total_cost,
        days=days,
        recommendations=data.get('recommendations', []),
        alerts=data.get('alerts', []),
        alternative_plans=data.get('alternative_plans', [])
    )

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    print("🚀 Starting Voyager API Server...")
    print("📍 Available endpoints:")
    print("  GET  /api/health")
    print("  POST /api/itinerary")
    print("  POST /api/itinerary/adapt")
    print("  GET  /api/destinations")
    print("  GET  /api/destinations/<destination>/activities")
    print("\n🌐 Server running on http://localhost:5000")

    app.run(debug=True, host='0.0.0.0', port=5000)