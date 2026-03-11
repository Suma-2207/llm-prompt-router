import os
import google.generativeai as genai
from .prompts import PROMPTS
from .logger import log_route

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash-latest")


def route_and_respond(message: str, intent_data: dict):

    intent = intent_data["intent"]
    confidence = intent_data["confidence"]

    if intent == "unclear":

        response = (
            "Could you clarify your request? "
            "Are you asking about coding, data analysis, writing, or career advice?"
        )

        log_route(intent, confidence, message, response)

        return response

    system_prompt = PROMPTS.get(intent)

    prompt = f"""
{system_prompt}

User question:
{message}
"""

    response = model.generate_content(prompt)

    final_response = response.text

    log_route(intent, confidence, message, final_response)

    return final_response