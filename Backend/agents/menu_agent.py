from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def handle(params):
    day = params.get("day", "Monday")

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

        return response.data

    except Exception as e:
        print(f"[menu_agent error]: {e}")
        return [{"item": "Error", "price": "N/A"}]
