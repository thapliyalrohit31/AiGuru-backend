from passlib.context import CryptContext
from jose import jwt
# Header (Part 1): Specifies the token type ("typ": "JWT") and the hashing algorithm used ("alg": "HS256" or RS256), as noted by jwt.io.
# Payload (Part 2): Contains the claims, which are statements about an entity (typically, user data) and additional data. Claims are categorized into:
# Registered Claims: Pre-defined claims (iss, sub, aud, exp, iat).
# Public/Private Claims: Custom information added by developers.
# Signature (Part 3): Created by hashing the encoded header and payload with a secret key, ensuring the token has not been tampered with. 

from datetime import datetime,timedelta
from app.core.config import SECRET_KEY,ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES

pwd_context = CryptContext(schemes=["bcrypt"],deprecated = "auto")

def hash_password(password : str):
    return pwd_context.hash(password)

def verify_password(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

def create_access_token(data:dict):
    to_encode_data = data.copy()
    expire = datetime.utcnow() + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode_data.update({"exp":expire})
    return jwt.encode(to_encode_data,SECRET_KEY,algorithm=ALGORITHM)

