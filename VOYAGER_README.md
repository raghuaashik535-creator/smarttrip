# 🚀 Voyager - AI Travel Itinerary Platform

**Voyager** is an intelligent travel companion that creates hyper-personalized, real-time adaptive travel itineraries. It understands traveler psychology, logistics complexity, and delivers experiences that matter—not just bucket-list checkboxes.

## 🌟 System Overview

Voyager consists of three main components:

1. **Frontend** (`voyager.html`) - Modern web interface with Material Design
2. **Backend API** (`voyager_api.py`) - Flask REST API for itinerary generation
3. **Core Engine** (`voyager_backend.py`) - Multi-objective optimization engine
4. **Client Library** (`voyager_client.js`) - JavaScript API client

## 🛠️ Quick Start

### Prerequisites
- Python 3.8+
- Flask and Flask-CORS

### Installation

1. **Install Python dependencies:**
   ```bash
   cd travel-itinerary-planner
   pip install -r requirements.txt
   ```

2. **Start the Backend API:**
   ```bash
   python ../voyager_api.py
   ```
   The API will run on `http://localhost:5000`

3. **Open the Frontend:**
   Open `voyager.html` in your web browser. The page will automatically connect to the backend API.

### First Time Usage

1. **Create Your Profile:** The profile modal will appear automatically on first visit
2. **Save & Continue:** After completing your profile, click "Save Profile & Generate Itinerary"
3. **Select Destination:** Choose from available destinations (Paris, Tokyo, Bali)
4. **Choose Trip Duration:** Select how many days you want to travel (1-14 days)
5. **Get Your Itinerary:** Voyager will generate a personalized day-by-day itinerary matched to your preferences
6. **Adapt in Real-time:** Use the adaptation controls to adjust for weather or energy levels

### Update Your Profile

Click the **"Create/Update Profile"** button at the top of the page anytime to modify your preferences. Your profile is saved locally so you don't lose your preferences between sessions.

## 🎯 How It Works

### 1. User Profiling Engine
When you first open Voyager, you'll be presented with a comprehensive profile modal that collects:

**Travel Goals:** Choose what motivates your trip
- Relaxation, Adventure, Culture, Food, Spiritual, Professional

**Budget Parameters:**
- Total budget for the entire trip
- Daily spending limit
- Budget flexibility (1-10 scale)

**Travel Style:**
- Luxury (5-star experiences)
- Comfort (3-4 star hotels)
- Budget-conscious (hostels/local)
- Mixed or flexible

**Interests:** Select multiple interests that matter to you
- Art, Nature, Food, Nightlife, History, Spirituality, Sports, Wellness

**Constraints & Accessibility:**
- Mobility (full, limited, wheelchair)
- Dietary preferences (vegetarian, vegan, halal, gluten-free)
- Fear factors (heights, water, crowds)

**Energy Profile:**
- Chronotype (early riser, night owl, flexible)
- Activity intensity (1-10 scale)

**Travel Companions:**
- Traveling solo, as a couple, family, or group
- Specify group size if applicable

### 2. Multi-Objective Optimization
The itinerary generation balances five key objectives:
- **Interest Alignment** (40%) - Matches user preferences
- **Budget Adherence** (25%) - Stays within financial constraints
- **Energy Balance** (20%) - Maintains sustainable activity levels
- **Time Efficiency** (10%) - Minimizes travel time between activities
- **Experience Variety** (5%) - Provides diverse experiences

### 3. Real-Time Adaptation
The system continuously adapts to changing conditions:
- **Weather Integration** - Switches to indoor activities during bad weather
- **Transport Monitoring** - Adjusts schedules for delays
- **Local Events** - Incorporates spontaneous local happenings
- **Energy-Based Adaptation** - Reduces activity intensity when user energy is low

## 📡 API Endpoints

### Generate Itinerary
```http
POST /api/itinerary
Content-Type: application/json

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
  "user_energy": "medium"
}
```

### Adapt Itinerary
```http
POST /api/itinerary/adapt
Content-Type: application/json

{
  "original_itinerary": {...},
  "new_weather": {"condition": "rain", "temperature": 15},
  "new_energy": "low"
}
```

### Get Destinations
```http
GET /api/destinations
```

### Get Destination Activities
```http
GET /api/destinations/{destination}/activities
```

## 🎨 Supported Destinations

Currently supported destinations with curated activities:
- **Paris** - Cultural, food, nature activities
- **Tokyo** - Cultural, food, nature, nightlife activities
- **Bali** - Cultural, food, nature, nightlife activities

## 🔧 Customization

### Adding New Destinations
1. Add destination data to `voyager_backend.py` in the `activity_database`
2. Include activities categorized by type (cultural, food, nature, nightlife)
3. Each activity should have: title, description, cost, duration, energy level

### Modifying Optimization Weights
Adjust the weights in the `generate_optimized_itinerary` method:
```python
# Current weights: interest (40%), budget (25%), energy (20%), time (10%), variety (5%)
```

## 📊 Output Format

The system returns itineraries in this JSON structure:
```json
{
  "destination": "Paris",
  "total_estimated_cost": "$450.00",
  "days": [
    {
      "day": 1,
      "activities": [
        {
          "time": "morning",
          "title": "Louvre Museum",
          "description": "World's largest art museum",
          "location": "Louvre Museum area, Paris",
          "cost": "$17.00",
          "travel_time": "5 minutes"
        }
      ]
    }
  ],
  "recommendations": ["Download offline maps", "Stay hydrated"],
  "alerts": ["Weather alert: Indoor alternatives suggested"],
  "alternative_plans": [
    {
      "type": "budget_conscious",
      "description": "Reduced-cost version",
      "adjustments": ["Use public transport"],
      "estimated_savings": 100.0
    }
  ]
}
```

## 🚀 Advanced Features

### Real-Time Adaptation
- Weather monitoring and indoor alternatives
- Transport delay detection and rescheduling
- Energy level monitoring and activity adjustment
- Local event integration

### Learning System
- Activity rating tracking
- Preference weight updates
- "Surprise favorites" identification
- Continuous improvement from feedback

### Smart Recommendations
- Style-based suggestions (luxury → premium experiences)
- Traveler-based advice (family → kid-friendly activities)
- Interest-focused tips (food → local markets)
- General travel best practices

## 🔮 Future Enhancements

- **Real API Integration** - Connect to actual weather/transport/event APIs
- **Machine Learning** - Advanced preference prediction models
- **Social Features** - Group trip coordination
- **Mobile App** - Native mobile companion
- **Booking Integration** - Direct reservation capabilities
- **Multi-language Support** - International traveler support

## 🤝 Contributing

This system is designed to provide hyper-personalized travel experiences through intelligent profiling, optimization, and real-time adaptation.

---

*Built with ❤️ for travelers who seek meaningful journeys beyond tourist traps*