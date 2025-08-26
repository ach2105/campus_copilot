# backend/agents/places_agent.py

from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def handle(params):
    name = params.get("name")

    if not name:
        return [{"info": "Please provide the place name (e.g., Library, Canteen)."}]

    try:
        response = (
            supabase
            .table("places")
            .select("*")
            .ilike("name", f"%{name}%")
            .execute()
        )

        data = response.data

        if not data:
            return [{"info": f"No place found matching '{name}'."}]

        results = []
        for place in data:
            results.append({
                "name": place.get("name", "Unknown"),
                "type": place.get("type", "General"),
                "description": place.get("description", ""),
                "map_url": place.get("map_url", "")
            })

        return results

    except Exception as e:
        print(f"[PlacesAgent Error] {e}")
        return [{"info": "⚠️ Error fetching place details. Please try again later."}]
