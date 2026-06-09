# The function of this file is to check whether the request is authorized or not [Verification of the protected routes]

from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from .jwt_handler import decodeJWT


class jwtBearer(HTTPBearer):
    def __init__(self, auto_Error: bool = True):
        super(jwtBearer, self).__init__(auto_error=auto_Error)

    async def __call__(self, request: Request):
        credentials: HTTPAuthorizationCredentials = await super(jwtBearer, self).__call__(request)
        if not credentials or credentials.scheme != "Bearer":
            raise HTTPException(status_code=403, detail="Invalid or Expired Token!")
        if not decodeJWT(credentials.credentials):
            raise HTTPException(status_code=403, detail="Invalid or Expired Token!")
        return credentials.credentials


class adminBearer(HTTPBearer):
    def __init__(self, auto_Error: bool = True):
        super(adminBearer, self).__init__(auto_error=auto_Error)

    async def __call__(self, request: Request):
        credentials: HTTPAuthorizationCredentials = await super(adminBearer, self).__call__(request)
        if not credentials or credentials.scheme != "Bearer":
            raise HTTPException(status_code=403, detail="Invalid or Expired Token!")
        payload = decodeJWT(credentials.credentials)
        if not payload:
            raise HTTPException(status_code=403, detail="Invalid or Expired Token!")
        if not payload.get("is_admin"):
            raise HTTPException(status_code=403, detail="Admin access required!")
        return credentials.credentials