from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from uuid import uuid4

from app.db.dependencies import get_current_user
from app.services.interview_service import handle_chat

from app.schemas.interview import ChatRequest
from app.services.speech_service import (speech_to_text, text_to_speech)
from app.db.session_queries import create_session
from fastapi.responses import FileResponse
from app.db.message_queries import get_history
from app.db.session_queries import get_session
router = APIRouter()



from fastapi import APIRouter, UploadFile, File, HTTPException
from uuid import uuid4
from PyPDF2 import PdfReader
from io import BytesIO


@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...), user: dict = Depends(get_current_user)):

    content = await file.read()

    # 🔹 Handle based on file type
    if file.filename.endswith(".txt"):
        text = content.decode("utf-8")

    elif file.filename.endswith(".pdf"):
        pdf = PdfReader(BytesIO(content))
        text = ""

        for page in pdf.pages:
            text += page.extract_text() or ""

    else:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type. Use .txt or .pdf"
        )

    # 🔹 Save resume
    session_id = str(uuid4())
    create_session(session_id,user["user_id"],text)
    

    return {
        "session_id": session_id,
        "message": "Resume uploaded successfully"
    }


# 🔹 Chat Endpoint
@router.post("/chat")
def chat(req: ChatRequest):

    if not req.session_id:
        raise HTTPException(
            status_code=400,
            detail="session_id is required"
        )

    session = get_session(req.session_id)

    if not session:
        raise HTTPException(
            status_code=400,
            detail="Session not found. Upload resume first."
        )

    response = handle_chat(req.session_id, req.message)

    return {
        "session_id": req.session_id,
        "response": response["response"]
    }
    


    
@router.post("/voice-chat")
async def voice_chat(session_id: str, file: UploadFile = File(None)):
    if not session_id:
        raise HTTPException(
            status_code=400,
            detail="session_id is required"
        )

    session = get_session(session_id)
    
    if not session:
        raise HTTPException(
            status_code=400,
            detail="Session not found. Upload resume first."
        )
    history = get_history(session_id)
    
    if not history and file is None:
        response = handle_chat(session_id, None)
    else:
        if file is None:
            raise HTTPException(
                status_code=400,
                detail="voice file is required"
            )
        
        text = speech_to_text(file.file)
        response = handle_chat(session_id, text)
    # voice_response = text_to_speech(response["response"])
    # return FileResponse(voice_response, media_type="audio/mpeg", filename="response.mp3")
    return {
        "session_id": session_id,
        "response": response["response"]
    }