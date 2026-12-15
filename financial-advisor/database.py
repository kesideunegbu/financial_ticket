
import os
from dotenv import load_dotenv
from supabase import create_client

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Missing Supabase credentials")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def authenticate_user(email, password):
    result = supabase.auth.sign_in_with_password({
        "email": email,
        "password": password
    })

    return result.user.id


def create_conversation(user_id, title="New Conversation"):
    result = supabase.table("conversations").insert({
        "user_id": user_id,
        "title": title
    }).execute()

    return result.data[0]["conversation_id"]


def save_message(conversation_id, role, content):
    result = supabase.table("Messages").insert({
        "conversation_id": conversation_id,
        "role": role,
        "content": content
    }).execute()

    return result.data[0]


def get_messages(conversation_id):
    result = (
        supabase.table("Messages")
        .select("*")
        .eq("conversation_id", conversation_id)
        .order("created_at")
        .execute()
    )

    return result.data
