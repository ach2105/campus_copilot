import os
import openai
import json
from dotenv import load_dotenv

from agents import (
    timetable_agent,
    faculty_agent,
    menu_agent,
    events_agent,
    places_agent,
    newcomer_agent  # ✅ New agent included
)

# Load environment variables
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# -------------------------
# LLM-based Intent Classifier
# -------------------------

def classify_intent(message: str) -> dict:
    system_prompt = (
        "You are a helpful campus assistant. "
        "Classify the user’s question into one of: timetable, faculty, menu, events, places, newcomer, general. "
        "Extract any parameters like subject, day, name, type, or location etc. "
        "Respond ONLY in valid JSON like this:\n"
        "{\"intent\": \"timetable\", \"params\": {\"day\": \"Monday\"}}"
    )

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo-0125",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ],
            temperature=0.3,
            max_tokens=150
        )

        content = response.choices[0].message["content"]
        print("🔍 RAW LLM RESPONSE:", content)

        return json.loads(content)

    except Exception as e:
        print(f"[Error in classify_intent]: {e}")
        return {"intent": "general", "params": {}}

# -------------------------
# Routing to Functional Agents
# -------------------------

def route_to_agent(intent: str, params: dict):
    try:
        match intent:
            case "timetable":
                return timetable_agent.handle(params)
            case "faculty":
                return faculty_agent.handle(params)
            case "menu":
                return menu_agent.handle(params)
            case "events":
                return events_agent.handle(params)
            case "places":
                return places_agent.handle(params)
            case "newcomer":  # ✅ New routing logic
                return newcomer_agent.handle(params)
            case _:
                return [{"info": "🤖 I’m not sure how to help with that."}]
    except Exception as e:
        print(f"[Error in route_to_agent]: {e}")
        return [{"info": "⚠️ Something went wrong processing your request."}]
