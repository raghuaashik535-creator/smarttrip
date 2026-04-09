# Voyager - AI Travel Itinerary Platform

🚀 **Voyager** is an intelligent travel companion that creates hyper-personalized, real-time adaptive travel itineraries. It understands traveler psychology, logistics complexity, and delivers experiences that matter—not just bucket-list checkboxes.

## 🌟 Core Features

### 1. Advanced User Profiling Engine
- **Initial Assessment**: Comprehensive profiling covering travel goals, budget, interests, constraints, energy profiles, and companion dynamics
- **Ongoing Learning**: Tracks trip feedback, ratings, and preferences to continuously improve recommendations
- **Multi-dimensional Analysis**: Considers psychological factors, practical constraints, and personal preferences

### 2. Multi-Objective Itinerary Optimization
- **Interest Alignment**: Maximizes activities matching user preferences
- **Budget Optimization**: Maintains spending within flexible constraints
- **Energy Balance**: Distributes activities to prevent fatigue
- **Time Efficiency**: Minimizes wasted time between activities
- **Variety Management**: Avoids repetitive experiences

### 3. Real-Time Adaptation Engine
- **Weather Integration**: Automatically switches to indoor alternatives during bad weather
- **Transport Monitoring**: Adjusts schedules for delays or cancellations
- **Local Events**: Incorporates spontaneous local happenings
- **Dynamic Optimization**: Continuously refines itineraries based on real-time data

### 4. Intelligent Learning System
- **Feedback Processing**: Learns from post-trip ratings and reviews
- **Preference Evolution**: Builds long-term preference models
- **Surprise Discovery**: Identifies and promotes unexpectedly enjoyable activities

## 🏗️ System Architecture

```
Voyager AI Platform
├── User Profiling Engine
│   ├── Initial Assessment Module
│   ├── Ongoing Learning Module
│   └── Preference Analysis
├── Itinerary Generation Engine
│   ├── Multi-Objective Optimizer
│   ├── Activity Database
│   └── Constraint Solver
├── Real-Time Adaptation Engine
│   ├── Weather Integration
│   ├── Transport Monitoring
│   └── Event Incorporation
└── Data Management Layer
    ├── Weather APIs
    ├── Transport APIs
    └── Local Events APIs
```

## 📋 User Profiling Dimensions

### Travel Goals
- Relaxation, Adventure, Culture, Food, Spiritual, Professional

### Budget Parameters
- Total budget, Daily spending limits, Flexibility tolerance

### Travel Style
- Luxury (5-star), Comfort (3-4 star), Budget (hostels), Mixed

### Interests
- Art, Nature, Food, Nightlife, History, Spirituality, Sports, Wellness

### Constraints
- Mobility limitations, Dietary needs, Language preferences, Fear factors

### Energy Profile
- Chronotype (early riser/night owl), Activity intensity preference

### Travel Companions
- Solo, Couple, Family, Group dynamics

## 🎯 Multi-Objective Optimization

The system optimizes itineraries across five key dimensions:

1. **Interest Satisfaction** (40%): Alignment with user preferences
2. **Budget Adherence** (25%): Staying within financial constraints
3. **Energy Balance** (20%): Sustainable activity distribution
4. **Time Efficiency** (10%): Minimizing transitions and downtime
5. **Experience Variety** (5%): Diverse activity selection

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Required packages listed in `requirements.txt`

### Installation
```bash
pip install -r requirements.txt
```

### Running the Application
```bash
python run.py
```

### Usage Flow
1. **Create Profile**: Complete the comprehensive initial assessment
2. **Generate Itinerary**: Specify destination, duration, and dates
3. **Real-Time Adaptation**: System automatically adjusts for conditions
4. **Trip Execution**: Follow the optimized schedule
5. **Feedback Learning**: Rate activities to improve future recommendations

## 📁 Project Structure

```
travel-itinerary-planner/
├── src/
│   ├── __init__.py
│   ├── user_profile.py      # Advanced user profiling system
│   ├── planner.py           # Multi-objective itinerary generation
│   ├── bot.py              # Intelligent chatbot interface
│   ├── adapter.py          # Real-time adaptation engine
│   ├── data.py             # Data management and API integrations
│   └── optimizer.py        # Legacy optimizer (being phased out)
├── tests/
│   ├── test_adapter.py
│   ├── test_optimizer.py
│   └── test_planner.py
├── user_profiles/          # Saved user profiles (created at runtime)
├── README.md
├── requirements.txt
└── run.py                  # Main application entry point
```

## 🔧 Key Components

### UserProfile Class
- Comprehensive user modeling with 15+ attributes
- JSON serialization for persistence
- Learning algorithms for preference evolution

### ItineraryGenerationEngine
- Activity database with 20+ predefined activities
- Multi-objective optimization algorithm
- Weather and constraint-aware planning

### VoyagerChatbot
- Interactive assessment with smart question flow
- Multi-select and range input handling
- Feedback processing and learning

### AdaptationEngine
- Real-time condition monitoring
- Automatic activity substitution
- Energy and schedule optimization

## 🎨 Activity Categories

- **Adventure**: Hiking, Scuba Diving, Rock Climbing
- **Culture**: Museum Visits, Historical Tours, Art Galleries
- **Food**: Street Food Tours, Cooking Classes, Fine Dining
- **Nature**: National Parks, Beach Days, Wildlife Safaris
- **Wellness**: Yoga, Spa Treatments, Meditation
- **Nightlife**: Live Music, Bar Hopping, Cultural Shows

## 📊 Metrics & Analytics

The system provides optimization metrics for each itinerary:
- **Budget Utilization**: Percentage of budget used
- **Interest Satisfaction**: How well activities match preferences
- **Energy Balance**: Distribution quality across days

## 🔮 Future Enhancements

- Integration with real weather/transport APIs
- Machine learning for preference prediction
- Social features for group trip coordination
- Mobile app companion
- Integration with booking systems
- Advanced NLP for natural conversation

## 🤝 Contributing

This is an advanced AI travel planning system designed to provide hyper-personalized travel experiences through intelligent profiling, optimization, and real-time adaptation.

---

*Built with ❤️ for travelers who seek meaningful journeys*
│   ├── data.py         # Mock data functions simulating external data sources
│   └── __init__.py     # Marks the directory as a Python package
├── tests
│   ├── test_planner.py # Unit tests for the ItineraryPlanner class
│   ├── test_optimizer.py# Unit tests for the Optimizer class
│   └── test_adapter.py  # Unit tests for the AdaptationEngine class
├── requirements.txt     # Lists project dependencies
├── README.md            # Project documentation
└── run.py               # Entry point for the application
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd travel-itinerary-planner
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   python run.py
   ```

## Usage Guidelines

- Follow the prompts in the chatbot interface to enter your name, budget, interests, and energy level.
- The application will generate an itinerary based on your inputs.
- The itinerary will be updated in real-time based on weather and transport conditions.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.