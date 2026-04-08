from fastapi import HTTPException, status
from datetime import datetime, timedelta
from app.middleware.security import hash_password, verify_password, create_access_token, create_refresh_token
from app.middleware.core import settings
from app.repository.auth.user_auth_repo import email_exist_check, get_user_by_email, create_user, root_user, store_tokens
from app.models.user_model import UserRegister

ACCESS_TOKEN_EXP = settings.ACCESS_TOKEN_EXPIRE_MINUTES
REFRESH_TOKEN_EXP = settings.REFRESH_TOKEN_EXPIRE_DAYS

def generate_tokens(email: str, role: str):

    token_data = {"sub": email, "role": role}
    access_token = create_access_token(token_data, timedelta(minutes=ACCESS_TOKEN_EXP))
    refresh_token = create_refresh_token(token_data, timedelta(days=REFRESH_TOKEN_EXP))

    return access_token, refresh_token

async def register(user: UserRegister):
    if await email_exist_check(user.email):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")

    role = await root_user()
    user_doc = {
        "name": user.name,
        "email": user.email,
        "ph_no": user.ph_no,
        "is_active": user.is_active,
        "role": role,
        "hashed_password": hash_password(user.password),
        "login_at": None
    }
    await create_user(user_doc)

    access_token, refresh_token = generate_tokens(user.email, role)
    await store_tokens(user.email, access_token, refresh_token)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

async def login(email: str, password: str):
    user = await get_user_by_email(email)

    if not user or not verify_password(password, user["hashed_password"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    access_token, refresh_token = generate_tokens(user["email"], user["role"])
    await store_tokens(user["email"], access_token, refresh_token)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


