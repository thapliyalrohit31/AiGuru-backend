sessions = {}

def save_resume(session_id: str, resume_text: str):
    sessions[session_id] = {
        "resume": resume_text,
        "history": []
    }

def get_session(session_id: str):
    return sessions.get(session_id)