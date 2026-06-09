# This file is responsible for singing, encoding, decoding and returning JWTs.
import time
import jwt
from decouple import config

JWT_SECRET = config("secret")
JWT_ALGORITHM = config("algorithm")

# Function returns the generated Token (JWTs)
def token_response(token: str):
    return {
        "access_token": token
    }
    
# Function used for singing the JWT string
def signJWT(user_id: str, is_admin: bool = False):
    payload = {
        "user_id": user_id,
        "is_admin": is_admin,
        "expires": time.time() + 600
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token_response(token)


def decodeJWT(token: str):
    try:
        decode_token = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return decode_token if decode_token["expires"] >= time.time() else None
    except:
        return {}