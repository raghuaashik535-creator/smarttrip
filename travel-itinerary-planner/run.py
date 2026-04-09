from src.bot import VoyagerChatbot
from src.planner import ItineraryGenerationEngine
from src.adapter import AdaptationEngine
from src.user_profile import UserProfile
from datetime import datetime
import os

class VoyagerAI:
    """Main Voyager AI Travel Companion System"""

    def __init__(self):
        self.chatbot = VoyagerChatbot()
        self.planner = ItineraryGenerationEngine()
        self.adapter = AdaptationEngine()
        self.current_profile = None
        self.profiles_dir = "user_profiles"

        # Create profiles directory if it doesn't exist
        if not os.path.exists(self.profiles_dir):
            os.makedirs(self.profiles_dir)

    def run(self):
        """Main application loop"""
        print("🚀 Starting Voyager - AI Travel Itinerary Platform\n")

        while True:
            self._show_main_menu()
            choice = input("Enter your choice (1-4): ").strip()

            if choice == '1':
                self._create_new_profile()
            elif choice == '2':
                self._load_existing_profile()
            elif choice == '3':
                self._generate_itinerary()
            elif choice == '4':
                self._process_trip_feedback()
            elif choice == '5':
                print("👋 Thank you for using Voyager! Safe travels!")
                break
            else:
                print("❌ Invalid choice. Please try again.")

    def _show_main_menu(self):
        """Display main menu"""
        print("\n" + "="*50)
        print("🏖️  VOYAGER - AI Travel Itinerary Platform")
        print("="*50)
        print("1. Create New Travel Profile")
        print("2. Load Existing Profile")
        print("3. Generate Itinerary")
        print("4. Process Trip Feedback")
        print("5. Exit")
        print("="*50)

        if self.current_profile:
            print(f"📋 Current Profile: {self.current_profile.user_id}")
        else:
            print("📋 No profile loaded")

    def _create_new_profile(self):
        """Create a new user profile"""
        print("\n🆕 Creating New Travel Profile")
        self.current_profile = self.chatbot.conduct_initial_assessment()

        # Save profile
        filename = f"{self.profiles_dir}/{self.current_profile.user_id}.json"
        self.current_profile.save_to_file(filename)
        print(f"💾 Profile saved to {filename}")

    def _load_existing_profile(self):
        """Load an existing profile"""
        print("\n📂 Loading Existing Profile")

        # List available profiles
        if not os.path.exists(self.profiles_dir):
            print("❌ No profiles directory found.")
            return

        profiles = [f for f in os.listdir(self.profiles_dir) if f.endswith('.json')]
        if not profiles:
            print("❌ No saved profiles found.")
            return

        print("Available profiles:")
        for i, profile in enumerate(profiles, 1):
            profile_id = profile.replace('.json', '')
            print(f"{i}. {profile_id}")

        try:
            choice = int(input("Enter profile number: ")) - 1
            if 0 <= choice < len(profiles):
                filename = f"{self.profiles_dir}/{profiles[choice]}"
                self.current_profile = UserProfile.load_from_file(filename)
                print(f"✅ Profile {self.current_profile.user_id} loaded successfully!")
            else:
                print("❌ Invalid choice.")
        except ValueError:
            print("❌ Please enter a valid number.")

    def _generate_itinerary(self):
        """Generate a personalized itinerary"""
        if not self.current_profile:
            print("❌ Please load or create a profile first.")
            return

        print("
🎯 Generating Personalized Itinerary"        print(f"User: {self.current_profile.user_id}")

        # Get trip details
        destination = input("Enter destination: ").strip()
        if not destination:
            print("❌ Destination is required.")
            return

        try:
            days = int(input("Enter trip duration (days): ").strip())
            if days <= 0 or days > 30:
                print("❌ Please enter a valid number of days (1-30).")
                return
        except ValueError:
            print("❌ Please enter a valid number.")
            return

        start_date_input = input("Enter start date (YYYY-MM-DD) or press Enter for today: ").strip()
        if start_date_input:
            try:
                start_date = datetime.strptime(start_date_input, "%Y-%m-%d")
            except ValueError:
                print("❌ Invalid date format. Using today.")
                start_date = datetime.now()
        else:
            start_date = datetime.now()

        print(f"\n⏳ Generating optimized itinerary for {destination}...")
        print(f"Duration: {days} days starting {start_date.strftime('%Y-%m-%d')}")

        # Generate itinerary
        result = self.planner.generate_optimized_itinerary(
            self.current_profile, destination, days, start_date
        )

        # Display results
        self._display_itinerary(result, destination)

        # Check for real-time adaptations
        self._check_real_time_updates(result['itinerary'], destination)

    def _display_itinerary(self, result: dict, destination: str):
        """Display the generated itinerary"""
        itinerary = result['itinerary']
        metrics = result['optimization_metrics']

        print(f"\n🎉 Your Personalized {destination} Itinerary")
        print("="*60)

        for date, activities in itinerary.items():
            print(f"\n📅 {date}")
            if activities:
                for i, activity in enumerate(activities, 1):
                    print(f"  {i}. {activity.name}")
                    print(f"     📂 Category: {activity.category}")
                    print(f"     💰 Cost: ${activity.cost}")
                    print(f"     ⏱️  Duration: {activity.duration_hours} hours")
                    print(f"     ⚡ Energy: {activity.energy_level}/10")
                    if hasattr(activity, 'rating') and activity.rating != 5.0:
                        print(f"     ⭐ Rating: {activity.rating}/10")
                    print()
            else:
                print("  (Rest day or no suitable activities found)")

        print(f"\n💰 Total Estimated Cost: ${result['total_cost']:.2f}")
        print("📊 Optimization Metrics:"        print(".1f"        print(".1f"        print(".1f"
    def _check_real_time_updates(self, itinerary: dict, destination: str):
        """Check for real-time updates and adapt itinerary"""
        print("
🔄 Checking for real-time updates..."        adapted_itinerary = self.adapter.adapt(itinerary.copy(), destination)

        if adapted_itinerary != itinerary:
            print("⚠️  Itinerary adapted based on real-time conditions!")
            print("📋 Updated Itinerary:")
            for date, activities in adapted_itinerary.items():
                if activities != itinerary.get(date, []):
                    print(f"  {date}: {len(activities)} activities")
        else:
            print("✅ No adaptations needed - conditions are favorable!")

    def _process_trip_feedback(self):
        """Process feedback from completed trip"""
        if not self.current_profile:
            print("❌ Please load a profile first.")
            return

        destination = input("Enter the destination of your completed trip: ").strip()
        if not destination:
            print("❌ Destination is required.")
            return

        self.chatbot.process_trip_feedback(self.current_profile, destination)

        # Save updated profile
        filename = f"{self.profiles_dir}/{self.current_profile.user_id}.json"
        self.current_profile.save_to_file(filename)
        print(f"💾 Updated profile saved to {filename}")

if __name__ == "__main__":
    app = VoyagerAI()
    app.run()