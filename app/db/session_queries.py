from app.db.database import get_connection
from app.db.dependencies import get_current_user
from uuid import uuid4
def create_session(session_id, user_id, resume):
    db = get_connection()
    try:
        cursor = db.cursor()

        cursor.execute(
            """
            INSERT INTO sessions(session_id, user_id, resume)
            VALUES (%s, %s, %s)
            """,
            (session_id, user_id, resume)
        )

        db.commit()

    finally:
        cursor.close()
        db.close()

def get_session(session_id):
    db = get_connection()
    try:
        cursor = db.cursor()

        cursor.execute("""
            SELECT session_id, user_id, resume
            FROM sessions
            WHERE session_id = %s
        """, (session_id,))

        session = cursor.fetchone()

        if not session:
            return None

        return {
            "session_id": session[0],
            "user_id": session[1],
            "resume": session[2]
        }

    finally:
        cursor.close()
        db.close()

# 668b91dc-92ed-4cc4-8f6e-f1494562a443