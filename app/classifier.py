import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash-latest")


def classify_intent(message: str):

    try:

        prompt = f"""
Classify the user's intent.

Choose ONLY one label:

code
data
writing
career
unclear

User message:
{message}

Return ONLY the label.
"""

        response = model.generate_content(prompt)

        intent = response.text.strip().lower()

        if intent not in ["code", "data", "writing", "career"]:
            intent = "unclear"

        return {
            "intent": intent,
            "confidence": 0.9
        }

    except Exception as e:

        print("Classifier error:", e)

        return {
            "intent": "unclear",
            "confidence": 0.0
        }