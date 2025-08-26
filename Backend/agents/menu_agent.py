from supabase import create_client
import os
from dotenv import load_dotenv
import datetime

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def handle(params):
    raw_day = params.get("day", "Monday")

    # Convert "today" to weekday name
    if raw_day.lower() == "today":
        day = datetime.datetime.today().strftime('%A')  # e.g., "Monday"
    else:
        day = raw_day.capitalize()

    print(f"[menu_agent] Querying menu for: {day}")

    try:
        response = (
            supabase
            .table("menu")
            .select("*")
            .eq("day", day)
            .execute()
        )

        if not response.data:
            return [{"item": "Nothing found", "price": "N/A"}]

        # Format result safely
        formatted = []
        for row in response.data:
            formatted.append({
                "item": row.get("item", "Unnamed"),
                "price": row.get("price", "N/A")
            })

        return formatted

    except Exception as e:
        print(f"[menu_agent error]: {e}")
        return [{"item": "Error", "price": "N/A"}]
