from jose import JWTError,jwt
from fastapi import Depends,HTTPException, logger
from fastapi.security import OAuth2PasswordBearer

from app.core.config import SECRET_KEY,ALGORITHM

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(
    token: str = Depends(oauth2_scheme)
    
):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
    except JWTError:
        raise HTTPException(401, "Invalid token")
    except Exception as e:
        logger.error(e)
        raise HTTPException(500, "Internal Server Error")
    return payload


