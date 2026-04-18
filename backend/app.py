from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# MongoDB connection with error handling
MONGO_URL = os.getenv("MONGO_URL")
db = None
scores_collection = None

try:
    client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)  # 5-second timeout
    db = client["LoginFormPractice"]
    scores_collection = db["Scores"]

    # Test connection
    client.admin.command("ping")
    print("✅ MongoDB Connection Successful")
except ConnectionFailure as e:
    print(f"❌ MongoDB Connection Failed: {e}")

@app.route("/api", methods=["GET", "POST"])
def handle_request():
    if db is None:
        return jsonify({"error": "Database connection failed"}), 500

    if request.method == "POST":
        info = request.get_json()
        if not validate_score(info):
            return jsonify({"error": "Missing required fields"}), 400

        if add_score(info):
            return jsonify({"message": "Score inserted!"}), 201
        else:
            return jsonify({"error": "Score insertion failed!"}), 500
    else:
        result = get_all_scores()
        return jsonify(result)

def validate_score(info):
    """Check if the required fields exist in the request."""
    required_fields = {"name", "time", "difficulty"}
    return required_fields.issubset(info)

def add_score(info):
    """Insert a new score into the database."""
    if scores_collection is None:
        return False  # Prevent operations if DB connection fails
    try:
        scores_collection.insert_one({
            "Name": info["name"],
            "Time": info["time"],
            "Difficulty": info["difficulty"].lower()  # Convert difficulty to lowercase
        })
        return True
    except Exception as e:
        print(f"Error inserting score: {e}")
        return False

def get_all_scores():
    """Retrieve scores categorized by difficulty."""
    return {
        "easy": get_sorted_scores("easy"),    # Changed from "Easy"
        "medium": get_sorted_scores("medium"),
        "hard": get_sorted_scores("hard"),
        "insane": get_sorted_scores("insane")
    }

def get_sorted_scores(difficulty):
    """Fetch and sort scores by time for a given difficulty."""
    if scores_collection is None:
        return []
    try:
        scores = list(scores_collection.find(
            {"Difficulty": difficulty}, 
            {"_id": 0, "Name": 1, "Time": 1}
        ).sort("Time", 1))

        print(f"Fetched {len(scores)} scores for {difficulty}")  # Debugging
        return scores
    except Exception as e:
        print(f"Error fetching scores for {difficulty}: {e}")
        return []

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")  # Allow external access if needed
