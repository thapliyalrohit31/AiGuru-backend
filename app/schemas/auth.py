from pydantic import BaseModel,EmailStr
#FastAPI automatically:
# USING BASE MODEL
# Converts JSON → Python object(DICT)
# Validates types
# Throws error if invalid

# Gives you a ready-to-use object
class UserSignup(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"