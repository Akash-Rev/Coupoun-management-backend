from fastapi.security import OAuth2PasswordBearer
from fastapi import HTTPException, status, Depends
from app.middleware.security import verify_token
from typing import List

Outh2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def current_user(token: str = Depends(Outh2_scheme)):
    payload = verify_token(token)

    if not payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials")

    user_id = payload.get("sub")
    role = payload.get("role")

    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials")

    return {"user_id": user_id, "role": role}

def require_roles(*allowed_roles: str):
    async def role_checker(current_user: dict = Depends(current_user)):
        if current_user["role"] not in allowed_roles:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
        return current_user
    return role_checker


    