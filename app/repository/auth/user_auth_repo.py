from app.db.db import user_collection, token_collection
from datetime import datetime

users = user_collection()
tokens = token_collection()

async def email_exist_check(email: str) -> bool:
    return await users.find_one({"email": email}) is not None

async def get_user_by_email(email: str):
    return await users.find_one({"email": email})

async def create_user(user_doc: dict):
    result = await users.insert_one(user_doc)
    return str(result.inserted_id)

async def root_user() -> str:
    count = await users.count_documents({})
    return "admin" if count == 0 else "user"

async def store_tokens(email: str, access_token: str, refresh_token: str):
    await tokens.update_one(
        {"email": email},
        {"$set": {
            "email": email,
            "access_token": access_token,
            "refresh_token": refresh_token,
            "updated_at": datetime.utcnow()
        }},
        upsert=True
    )
