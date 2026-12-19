from data import DESTINATIONS

def recommend_destinations():
    return DESTINATIONS[:6]

def find_destination(name):
    key = name.lower().strip()
    for place in DESTINATIONS:
        if key in place["name"].lower() or place["name"].lower() in key:
            return place
    return {
        "name": name.title(), "state": "Custom destination",
        "description": "A custom destination. Add your own attractions and verify local information before travelling.",
        "attractions": ["Explore the city centre", "Visit a local cultural attraction", "Try local food", "Enjoy a relaxed evening"],
        "hotel_examples": ["Sample budget stay", "Sample mid-range stay"],
        "food_per_day": 700, "stay_per_day": 1800, "transport_per_day": 600, "activity_per_day": 500
    }

def generate_trip(source, destination, days, budget, interests, style):
    place = find_destination(destination)
    attractions = place["attractions"]
    selected = []
    interest_words = [x.lower() for x in interests]
    # Simple local preference matching; no external AI service.
    if interest_words:
        selected = [a for a in attractions if any(w in a.lower() for w in interest_words)]
    ordered = selected + [a for a in attractions if a not in selected]
    daily = []
    for i in range(days):
        a = ordered[(i * 2) % len(ordered)]
        b = ordered[(i * 2 + 1) % len(ordered)]
        if style == "relaxed":
            activities = [a]
        elif style == "packed":
            activities = [a, b, "Explore nearby local markets or cafés"]
        else:
            activities = [a, b]
        daily.append({"day": i + 1, "title": f"Day {i+1} in {place['name']}", "activities": activities})
    costs = {
        "Accommodation": place["stay_per_day"] * days,
        "Food": place["food_per_day"] * days,
        "Local transport": place["transport_per_day"] * days,
        "Activities": place["activity_per_day"] * days
    }
    total = sum(costs.values())
    return {
        "source": source or "Not specified", "destination": place["name"], "state": place["state"],
        "description": place["description"], "days": days, "budget": budget, "interests": interests,
        "daily": daily, "costs": costs, "total": total, "within_budget": total <= budget,
        "hotel_examples": place["hotel_examples"],
        "note": "All places, accommodation examples and costs are illustrative sample data, not live listings or quotations. Verify details before booking."
    }
