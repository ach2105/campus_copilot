# backend/agents/faculty_agent.py

from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def handle(params):
    subject = params.get("subject")

    if not subject:
        return [{"info": "Please specify a subject name to find the faculty handling it."}]

    try:
        # Query faculty table where the subject matches (case insensitive match)
        response = (
            supabase
            .table("faculty")
            .select("*")
            .ilike("subject", f"%{subject}%")
            .execute()
        )

        data = response.data

        if not data:
            return [{"info": f"No faculty found for subject '{subject}'."}]

        results = []
        for faculty in data:
            results.append({
                "name": faculty.get("name", "Unknown"),
                "subject": faculty.get("subject", subject),
                "email": faculty.get("email", "N/A")
            })

        return results

    except Exception as e:
        print(f"[FacultyAgent Error] {e}")
        return [{"info": "⚠️ Error fetching faculty details. Try again later."}]
