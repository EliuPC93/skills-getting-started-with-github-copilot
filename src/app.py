"""
Multilingual Bad Words Generator API

Learn expressions with English explanations. The original school activity
endpoints remain available for compatibility.
"""

from fastapi import FastAPI, HTTPException, Response
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path
from random import choice

app = FastAPI(title="Multilingual Bad Words Generator",
              description="Learn expressions from different languages with English explanations")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    }
}

expressions = [
    {
        "id": "es-mierda", "language": "Spanish", "language_code": "es",
        "expression": "¡Mierda!", "meaning": "Shit!",
        "explanation": "Literally 'shit'; an exclamation of frustration when something goes wrong.",
        "severity": "Strong",
    },
    {
        "id": "fr-merde", "language": "French", "language_code": "fr",
        "expression": "Merde !", "meaning": "Shit!",
        "explanation": "An exclamation of annoyance or frustration. Avoid it in polite conversation.",
        "severity": "Strong",
    },
    {
        "id": "de-scheisse", "language": "German", "language_code": "de",
        "expression": "Scheiße!", "meaning": "Shit!",
        "explanation": "Used when something goes badly, much like the English expletive.",
        "severity": "Strong",
    },
    {
        "id": "it-che-palle", "language": "Italian", "language_code": "it",
        "expression": "Che palle!", "meaning": "What a pain in the ass!",
        "explanation": "Literally 'what balls'; a vulgar way to complain about something boring or annoying.",
        "severity": "Moderate",
    },
    {
        "id": "pt-merda", "language": "Portuguese", "language_code": "pt",
        "expression": "Merda!", "meaning": "Shit!",
        "explanation": "A vulgar exclamation of frustration, used in both Portugal and Brazil.",
        "severity": "Strong",
    },
    {
        "id": "ja-kuso", "language": "Japanese", "language_code": "ja",
        "expression": "くそ！", "meaning": "Damn it! / Shit!",
        "explanation": "Read as 'kuso'. A rough expression of frustration; inappropriate in formal settings.",
        "severity": "Moderate",
    },
    {
        "id": "nl-verdorie", "language": "Dutch", "language_code": "nl",
        "expression": "Verdorie!", "meaning": "Darn it!",
        "explanation": "A mild, softened swear word used to express annoyance or disappointment.",
        "severity": "Mild",
    },
    {
        "id": "sv-javlar", "language": "Swedish", "language_code": "sv",
        "expression": "Jävlar!", "meaning": "Damn! / Damn it!",
        "explanation": "Literally 'devils'; used to express anger or surprise. It can sound quite rude.",
        "severity": "Moderate",
    },
    {
        "id": "fi-perkele", "language": "Finnish", "language_code": "fi",
        "expression": "Perkele!", "meaning": "Damn it!",
        "explanation": "A forceful swear word associated with the devil, used in anger or frustration.",
        "severity": "Strong",
    },
    {
        "id": "es-que-rollo", "language": "Spanish", "language_code": "es",
        "expression": "¡Qué rollo!", "meaning": "What a drag!",
        "explanation": "An informal complaint about something tedious, especially in Spain; not a strong swear.",
        "severity": "Mild",
    },
]


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/expressions/random")
def get_random_expression(response: Response, previous: str | None = None):
    """Pick an expression, avoiding the previous entry's language when known."""
    previous_language = next(
        (entry["language"] for entry in expressions if entry["id"] == previous),
        None,
    )
    candidates = [
        entry for entry in expressions if entry["language"] != previous_language
    ]
    response.headers["Cache-Control"] = "no-store"
    return choice(candidates)


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}
