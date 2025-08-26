from supabase import create_client
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Supabase config
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Create Supabase client
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def handle(params):
    name_query = params.get("name", "").strip().lower()

    try:
        query = supabase.table("places").select("*")

        # Filter only if a name is provided
        if name_query:
            query = query.ilike("name", f"%{name_query}%")

        response = query.execute()

        if not response.data:
            return [{
                "name": "Not found",
                "type": "N/A",
                "description": "No such place found on campus.",
                "map_url": "N/A"
            }]

        # Format the result
        return [
            {
                "name": row.get("name", "Unknown"),
                "type": row.get("type", "N/A"),
                "description": row.get("description", "N/A"),
                "map_url": row.get("map_url", "N/A")
            }
            for row in response.data
        ]

    except Exception as e:
        print(f"[places_agent error]: {e}")
        return [{
            "name": "Error",
            "type": "N/A",
            "description": "An error occurred while fetching the place.",
            "map_url": "N/A"
        }]
