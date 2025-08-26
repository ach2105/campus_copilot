# backend/agents/events_agent.py

from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def handle(params):
    try:
        # Optional: support filtering by category (e.g., "Tech" or "Cultural")
        category = params.get("category")

        query = supabase.table("events").select("*")
        if category:
            query = query.ilike("category", f"%{category}%")

        response = query.execute()
        events = response.data

        if not events:
            return [{"info": "No events found at the moment."}]

        result = []
        for event in events:
            result.append({
                "name": event.get("name", "Untitled Event"),
                "date": event.get("date", "TBD"),
                "location": event.get("location", "TBD"),
                "category": event.get("category", "General")
            })

        return result

    except Exception as e:
        print(f"[EventsAgent Error] {e}")
        return [{"info": "⚠️ Error fetching events. Try again later."}]
