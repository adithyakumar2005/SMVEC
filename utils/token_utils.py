import uuid
from datetime import datetime, timedelta
from db import get_db

def generate_reset_token(email):
    token = uuid.uuid4().hex
    expires_at = (datetime.now() + timedelta(minutes=15)).strftime("%Y-%m-%d %H:%M:%S")

    conn = get_db()
    conn.execute("INSERT INTO reset_tokens (token, email, expires_at) VALUES (?, ?, ?)", 
                 (token, email, expires_at))
    conn.commit()
    return token

def verify_token(token):
    conn = get_db()
    cursor = conn.execute("SELECT email, expires_at FROM reset_tokens WHERE token = ?", (token,))
    row = cursor.fetchone()

    if row:
        expires_at = datetime.strptime(row["expires_at"], "%Y-%m-%d %H:%M:%S")
        if datetime.now() < expires_at:
            return row["email"]

    return None
