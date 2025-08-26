# backend/main.py
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from orchestrator import classify_intent, route_to_agent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Use your frontend domain in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/ask")
async def ask(request: Request):
    body = await request.json()
    user_query = body.get("query", "")

    classification = classify_intent(user_query)
    intent = classification.get("intent")
    params = classification.get("params")

    result = route_to_agent(intent, params)

    return {
        "intent": intent,
        "params": params,
        "result": result
    }
