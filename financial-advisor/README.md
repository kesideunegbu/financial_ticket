# Financial Advisor: Database Layer

The database and data-access code behind an AI financial chatbot website with a built-in spending tracker. It was built in a team of 4 at **Code/Clash**, Towson University's 12-hour student hackathon (November 14, 2026).

This folder holds my part of the project: a **Supabase (PostgreSQL) database** and a **Python module** that handles user login and stores and retrieves chat histories, so users can save a conversation and pick it up again later.

## What it does

| Function (`database.py`) | Purpose |
|---|---|
| `authenticate_user(email, password)` | Signs a user in through Supabase Auth and returns their user ID |
| `create_conversation(user_id, title)` | Starts a new conversation for a user and returns its ID |
| `save_message(conversation_id, role, content)` | Stores one chat message (`user` or `assistant`) |
| `get_messages(conversation_id)` | Retrieves a conversation's messages in the order they were sent |

## Data model

- **User accounts:** handled by Supabase Auth
- **`conversations`:** `conversation_id`, `user_id`, `title`
- **`Messages`:** `conversation_id`, `role`, `content`, `created_at`

## Setup

1. Create a free project at [supabase.com](https://supabase.com) with the tables above and at least one test user.
2. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your own values. **Never commit `.env`.**

## Run the test

```
python test_database.py
```

The script logs in with the test account, creates a conversation, saves two messages, and reads them back. A successful run prints:

```
Logged in successfully: <user id>
Conversation created: <id>
Messages saved!
Retrieved messages:
user : Hello!
assistant : Hello! How can I help?
```

## Notes

- Verified end to end against a live Supabase project.
- Supabase pauses free projects after a period of inactivity. If the test fails with a connection error (`getaddrinfo failed`), restore the project from the Supabase dashboard and run it again.

## Built with

Python, Supabase, PostgreSQL, `python-dotenv`

## My role

Database developer on a team of 4. I designed and built the database and its Python integration, and co-built the website with the chatbot and spending tracker.
