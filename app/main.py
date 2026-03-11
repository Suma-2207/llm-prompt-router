from fastapi import FastAPI
from pydantic import BaseModel
from .classifier import classify_intent
from .router import route_and_respond

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


@app.post("/chat")
def chat(request: ChatRequest):

    intent_data = classify_intent(request.message)

    response = route_and_respond(request.message, intent_data)

    return {
        "intent": intent_data["intent"],
        "confidence": intent_data["confidence"],
        "response": response
    }