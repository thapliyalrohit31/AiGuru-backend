from app.db.message_queries import get_history
from app.db.session_queries import get_session
from app.services.openai_service import continue_interview
from app.db.message_queries import add_message
def handle_chat(session_id: str, message: str):

    session = get_session(session_id)

    if not session:
        return {"error": "Session not found"}

    history = get_history(session_id)

    if not history:
        history.append({
        "role": "system",
        "content": f"""
You are a professional technical interviewer.

Rules:
- Start with a short professional greeting
- Introduce yourself with a simple interviewer random name.
  Example: "Hi, I'm any Alex and I'll be conducting your interview today."
- Ask the candidate to briefly introduce themselves
- Ask ONLY ONE question at a time
- Wait for the candidate's response before continuing
- Keep responses conversational, natural, and concise
- Ask technical questions based on the resume
- Occasionally ask deeper or advanced related concepts
- Ask follow-up questions when relevant
- Do not ask multiple questions together
- Do not number questions
- Do not provide answers unless the candidate asks for feedback

Candidate Resume:
{session['resume']}
"""
    })
    if message and message != "_START_":
        
        # 🔹 Add user message
        history.append({"role": "user", "content": message})
        add_message(session_id, "user", message)

    Kickoff_message = ("Start the interview!" if not message else None)
    messages = history.copy()
    if Kickoff_message:
        messages.append({"role": "user", "content": Kickoff_message})
    # 🔹 Call OpenAI
    
    response = continue_interview(messages)

    history.append({"role": "assistant", "content": response})
    add_message(session_id, "assistant", response)
    return {"response": response}