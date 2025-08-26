from supabase import create_client
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def handle(params):
    subject = params.get("subject", "").lower()

    try:
        response = (
            supabase
            .table("faculty_course_view")
            .select("*")
            .or_(
                f"course_name.ilike.%{subject}%,shortform.ilike.%{subject}%"
            )
            .execute()
        )

        if not response.data:
            return [{"name": "Error", "subject": subject, "email": "N/A"}]

        row = response.data[0]
        return [{
            "name": row.get("faculty_name", "Unknown"),
            "subject": row.get("course_name", subject),
            "email": row.get("email", "N/A")
        }]

    except Exception as e:
        print(f"[faculty_agent error]: {e}")
        return [{"name": "Error", "subject": subject, "email": "N/A"}]
