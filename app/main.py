from fastapi import FastAPI
from app.api import auth, interview
from app.db.init_db import init_db

init_db()  # Initialize the database when the app starts
app = FastAPI(title="AiGuru Backend")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(interview.router, prefix="/interview", tags=["Interview"])


# 🔹 Run server directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)