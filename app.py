from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, save_trip, get_trips
from planner import generate_trip, recommend_destinations

app = Flask(__name__)
app.secret_key = "change-this-local-demo-secret"
init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = recommend_destinations()
    if request.method == "POST":
        source = request.form.get("source", "").strip()
        destination = request.form.get("destination", "").strip()
        days = request.form.get("days", "3")
        budget = request.form.get("budget", "10000")
        interests = request.form.getlist("interests")
        travel_style = request.form.get("travel_style", "balanced")
        try:
            days = max(1, min(14, int(days)))
            budget = max(0, float(budget))
        except ValueError:
            flash("Please enter a valid number of days and budget.", "error")
            return redirect(url_for("index"))
        if not destination:
            flash("Please enter a destination.", "error")
            return redirect(url_for("index"))
        plan = generate_trip(source, destination, days, budget, interests, travel_style)
        trip_id = save_trip(source, destination, days, budget, ", ".join(interests), travel_style)
        return render_template("result.html", plan=plan, trip_id=trip_id)
    return render_template("index.html", recommendations=recommendations)

@app.route("/history")
def history():
    return render_template("history.html", trips=get_trips())

@app.route("/chat", methods=["GET", "POST"])
def chat():
    answer = None
    question = ""
    if request.method == "POST":
        question = request.form.get("question", "").strip()
        answer = travel_answer(question)
    return render_template("chat.html", answer=answer, question=question)

def travel_answer(question):
    q = question.lower()
    responses = [
        (["budget", "cheap", "cost"], "Set your total budget first. Keep around 40% for stay, 30% for food and local transport, and 30% for activities and extra expenses. These are planning guidelines, not live prices."),
        (["pack", "packing", "carry"], "Pack weather-appropriate clothes, comfortable footwear, required medicines, ID, chargers, a power bank and copies of important bookings."),
        (["safe", "safety"], "Use registered accommodation and transport, keep emergency contacts handy, share your itinerary with someone you trust, and check local travel advisories."),
        (["family", "children"], "For a family trip, choose a relaxed itinerary, confirm child-friendly facilities, and avoid scheduling too many attractions in one day."),
        (["solo", "alone"], "For solo travel, research neighbourhoods, prefer well-reviewed accommodation, plan your arrival transport and keep someone updated."),
        (["best time", "season", "weather"], "The best season depends on the destination. Check a current local forecast and seasonal travel guidance before booking; this demo does not fetch live weather."),
        (["hotel", "stay"], "Compare location, recent reviews, cancellation terms and transport access. Hotel examples in this demo are illustrative only."),
        (["itinerary", "plan", "days"], "Enter your destination, number of days, budget and interests on the home page to generate a day-wise sample itinerary.")
    ]
    for keywords, response in responses:
        if any(word in q for word in keywords):
            return response
    return "I can help with trip budgets, packing, safety, family or solo travel, accommodation tips and itinerary planning. Try asking one of those questions."

if __name__ == "__main__":
    app.run(debug=True)
