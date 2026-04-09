class AdaptationEngine:
    def adapt(self, itinerary, city):
        weather = get_weather(city)
        transport = get_transport_status()

        print(f"\n[REAL-TIME UPDATE] Weather: {weather}, Transport: {transport}")

        if weather == "rainy":
            for day in itinerary:
                itinerary[day] = ["Museum Visit" if "Hiking" in act else act for act in itinerary[day]]

        if transport == "delayed":
            print("Transport delay detected. Adjusting schedule...")

        return itinerary