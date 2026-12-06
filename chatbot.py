import os
from dotenv import load_dotenv
from google import genai

# STEP 1: Load API key from .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("Error: Gemini API key not found!")
    print("Please check your .env file.")
    exit()

# STEP 2: Connect to Gemini
client = genai.Client(api_key=API_KEY)

# STEP 3: Select AI model
MODEL_NAME = "gemini-3.5-flash-lite"

# STEP 4: Store conversation history
history = []

# STEP 5: Welcome message
print("\n" + "=" * 45)
print("       WELCOME TO NUTRIBOT")
print("   Your Food & Nutrition Assistant")
print("=" * 45)

print("\nHello! I am NutriBot.")
print("I can help you with food and nutrition questions.")
print("Type 'exit' whenever you want to stop.\n")

# STEP 6: Start chatbot
while True:

    user_input = input("You: ").strip()

    # Stop chatbot
    if user_input.lower() == "exit":
        print("\nNutriBot: Thank you for chatting!")
        print("Stay healthy and eat well. Goodbye!")
        break

    # Check empty message
    if not user_input:
        print("NutriBot: Please type a question!")
        continue

    # STEP 7: Generate AI response
    try:
        prompt = """
You are NutriBot, a friendly food and nutrition assistant.

Your responsibilities:
1. Answer questions about healthy foods.
2. Suggest healthy breakfast, lunch and dinner ideas.
3. Explain vitamins, minerals, proteins and carbohydrates.
4. Suggest foods rich in different nutrients.
5. Give simple and easy-to-understand answers.
6. Be polite and friendly.
7. Use simple English.
8. Do not diagnose diseases or prescribe treatments.
9. For medical conditions, allergies or special diets,
   recommend consulting a qualified healthcare professional.

Previous conversation:
"""

        for old_user, old_bot in history:
            prompt += f"\nUser: {old_user}\nNutriBot: {old_bot}\n"

        prompt += f"\nUser: {user_input}\nNutriBot:"

        print("\nNutriBot is thinking...\n")

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        answer = response.text

        if not answer:
            print("NutriBot: Sorry, I could not generate an answer.")
            continue

        print("NutriBot:", answer)

        # Save conversation
        history.append((user_input, answer))

        # Keep the latest 10 conversations
        history = history[-10:]

    except Exception as e:
        print("\nNutriBot: Sorry, something went wrong.")
        print("Please check your internet connection or API settings.")
        print("Error details:", str(e))
        print()