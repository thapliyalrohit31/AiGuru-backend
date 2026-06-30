from app.db.database import get_connection


def get_history(session_id):
    db = get_connection()
    cursor = db.cursor()
    cursor.execute("""
        SELECT role,content from messages WHERE session_id = %s ORDER BY id ASC
        """,(session_id,))
    history = []
    for role, content in cursor.fetchall():
        history.append({"role": role, "content": content})
    cursor.close()
    db.close()
    return history

def add_message(session_id, role, content):
    
    db = get_connection()
    try:    
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO messages (session_id,role,content) VALUES (%s,%s,%s)
            """,(session_id,role,content))
        db.commit()
    finally:
        cursor.close()
        db.close()