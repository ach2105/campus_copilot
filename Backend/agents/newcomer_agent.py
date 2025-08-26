from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def handle(params):
    place_type = params.get("type", "")  # Optional filter

    try:
        query = supabase.table("newcomer_places").select("*")
        if place_type:
            query = query.ilike("type", f"%{place_type}%")
        response = query.execute()

        if not response.data:
            return [{"name": "No places found", "type": "N/A", "description": "N/A", "map_url": ""}]

        return response.data

    except Exception as e:
        print(f"[newcomer_agent error]: {e}")
        return [{"name": "Error", "type": "N/A", "description": "N/A", "map_url": ""}]
