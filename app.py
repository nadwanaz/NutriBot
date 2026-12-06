from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=API_KEY)

# Keep the model that worked in your terminal
MODEL_NAME = "gemini-3.5-flash-lite"

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"reply": "Please type a question."}), 400

    try:
        prompt = f"""
You are NutriBot, a friendly food and nutrition assistant.

Use simple English and clear explanations.
Help with healthy food choices, nutrients, meal ideas and recipes.
Do not diagnose diseases or prescribe treatments.
For medical conditions, allergies or special diets,
suggest speaking with a qualified healthcare professional.

User question: {message}
"""

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        answer = response.text or "Sorry, I couldn't create an answer."

        return jsonify({"reply": answer})

    except Exception as error:
        print("Gemini error:", error)
        return jsonify({
            "reply": "Sorry, the AI service is temporarily unavailable. Please try again."
        }), 503


@app.route("/bmi", methods=["POST"])
def bmi():
    data = request.get_json(silent=True) or {}

    try:
        height = float(data.get("height", 0))
        weight = float(data.get("weight", 0))

        if not (50 <= height <= 250 and 10 <= weight <= 500):
            return jsonify({"error": "Enter a height from 50–250 cm and weight from 10–500 kg."}), 400

        height_m = height / 100
        result = weight / (height_m * height_m)

        if result < 18.5:
            category = "Underweight"
        elif result < 25:
            category = "Healthy weight range"
        elif result < 30:
            category = "Overweight"
        else:
            category = "Obesity range"

        return jsonify({
            "bmi": round(result, 1),
            "category": category
        })

    except (TypeError, ValueError):
        return jsonify({"error": "Please enter valid numbers."}), 400


if __name__ == "__main__":
    app.run(debug=True)