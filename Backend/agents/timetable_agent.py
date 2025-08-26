# backend/agents/timetable_agent.py

from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

# Supabase connection
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def handle(params):
    day = params.get("day")

    if not day:
        return [{"info": "Please specify a day (e.g., Monday, Tuesday) to get your timetable."}]

    try:
        # Query the timetable table for the given day
        response = (
            supabase
            .table("timetable")
            .select("*")
            .eq("day", day)
            .execute()
        )

        data = response.data

        if not data:
            return [{"info": f"No classes found for {day}."}]

        # Format results
        results = []
        for entry in data:
            results.append({
                "course": entry.get("subject", "Unknown"),
                "start_time": entry.get("start_time", "N/A"),
                "end_time": entry.get("end_time", "N/A"),
                "room": entry.get("room", "N/A")
            })

        return results

    except Exception as e:
        print(f"[TimetableAgent Error] {e}")
        return [{"info": "⚠️ Failed to fetch timetable. Please try again."}]
