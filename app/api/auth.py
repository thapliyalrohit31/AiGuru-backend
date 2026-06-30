from fastapi import APIRouter,HTTPException
# APIRouter is used to group and manage related API routes in separate modules.
from app.schemas.auth import UserSignup,UserLogin,TokenResponse

from app.services.auth_service import signup as signup_user,login_user
from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm
router = APIRouter()

@router.post("/signup")
def signup(user: UserSignup):
    try:
        signup_user(user.email, user.password)
        return {"message": "User created successfully"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    try:
        token = login_user(
            form_data.username,
            form_data.password
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }

    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )
     
     
# @router.post("/login", response_model=TokenResponse)
# def login(user: UserLogin):
#     try:
#         token = login_user(user.email, user.password)
#         return {"access_token": token}
#     except ValueError as e:
#         raise HTTPException(status_code=401, detail=str(e))