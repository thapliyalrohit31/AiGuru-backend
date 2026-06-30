from app.core.security import hash_password,verify_password,create_access_token
from app.db.database import get_connection
from app.db.user_queries import create_user
from app.db.user_queries import get_user

def signup(email:str,password: str):
    db = get_connection()
    try:
        if get_user(db, email):
            raise ValueError("User already exists")
    
        hashed = hash_password(password)
        create_user(db, email, hashed)
    finally:        db.close()

def login_user(email:str,password: str):
    db = get_connection()
    try:
        user = get_user(db, email)
    finally:        db.close()
    
    if not user:
        raise ValueError("Invalid Credential")
    
    if not verify_password(password,user[2]):
        raise ValueError("Invalid Credential")
    
    token = create_access_token({
        "user_id": user[0],
        "sub":email})
    return token
