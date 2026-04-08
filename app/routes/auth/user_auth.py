from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.models.user_model import UserRegister
from app.services.auth.user_auth_service import register, login

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
async def register_route(user: UserRegister):
    return await register(user)

@router.post("/login")
async def login_route(form_data: OAuth2PasswordRequestForm = Depends()):
    return await login(form_data.username, form_data.password)

