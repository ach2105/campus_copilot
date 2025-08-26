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

    if raw_day.lower() == "today":
        day = datetime.datetime.today().strftime('%A')
    else:
        day = raw_day.capitalize()

    print(f"[timetable_agent] Looking for timetable on {day}")

    try:
        response = (
            supabase
            .table("timetable")
            .select("*")
            .eq("day", day)
            .execute()
        )

        if not response.data:
            return [{"course": "None", "start_time": "N/A", "end_time": "N/A", "room": "N/A"}]

        formatted = []
        for row in response.data:
            formatted.append({
                "course": row.get("course", "Unknown"),
                "start_time": row.get("start_time", "N/A"),
                "end_time": row.get("end_time", "N/A"),
                "room": row.get("room", "N/A")
            })

        return formatted

    except Exception as e:
        print(f"[timetable_agent error]: {e}")
        return [{"course": "Error", "start_time": "N/A", "end_time": "N/A", "room": "N/A"}]
