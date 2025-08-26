from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def handle(params):
    try:
        response = supabase.table("events").select("*").execute()

        if not response.data:
            return [{"name": "No events", "date": "N/A", "location": "N/A", "category": "N/A"}]

        return [
            {
                "name": e.get("name", "Unknown"),
                "date": e.get("date", "N/A"),
                "location": e.get("location", "N/A"),
                "category": e.get("category", "N/A")
            }
            for e in response.data
        ]

    except Exception as e:
        print(f"[events_agent error]: {e}")
        return [{"name": "Error", "date": "N/A", "location": "N/A", "category": "N/A"}]
