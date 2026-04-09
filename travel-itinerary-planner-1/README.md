# Travel Itinerary Planner

This project is an AI-powered travel itinerary planner that helps users create personalized travel plans based on their interests, budget, and energy levels. The application generates a travel itinerary for a specified number of days and adapts it in real-time based on weather and transport conditions.

## Features

- User interaction through a chatbot interface to collect personal preferences.
- Generation of a travel itinerary based on user interests and budget.
- Optimization of activities to fit within the user's budget.
- Real-time adaptation of the itinerary based on weather and transport status.

## Project Structure

```
travel-itinerary-planner
├── src
│   ├── bot.py          # Contains the TravelChatbot class for user interaction
│   ├── planner.py      # Defines the ItineraryPlanner class for itinerary generation
│   ├── optimizer.py    # Includes the Optimizer class for activity optimization
│   ├── adapter.py      # Contains the AdaptationEngine class for real-time updates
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