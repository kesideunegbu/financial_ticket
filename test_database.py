
import os
from dotenv import load_dotenv
from database import (
    authenticate_user,
    create_conversation,
    save_message,
    get_messages
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

email = os.getenv("TEST_EMAIL")
password = os.getenv("TEST_PASSWORD")

if not email or not password:
    raise ValueError("Missing test login credentials in .env")

user_id = authenticate_user(email, password)
print("Logged in successfully:", user_id)

conversation_id = create_conversation(user_id)
print("Conversation created:", conversation_id)

save_message(conversation_id, "user", "Hello!")
save_message(conversation_id, "assistant", "Hello! How can I help?")

print("Messages saved!")

messages = get_messages(conversation_id)

print("Retrieved messages:")
for message in messages:
    print(message["role"], ":", message["content"])
