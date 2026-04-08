from app.middleware.core import settings
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URL = settings.MONGO_URL
DB_NAME = settings.DB_NAME

client = AsyncIOMotorClient(MONGO_URL)
db = client[DB_NAME]

def connect_to_db():
    try:
        client.admin.command("ping")
        print(" MongoDB connected successfully")
    except Exception as e:
        print(f" MongoDB connection failed: {e}")

def close_db_connection():
    client.close()
    print(" MongoDB connection closed")


def coupon_collection():
    return db["coupons"]

def user_collection():
    return db["users"]

def redeemed_collection():
    return db["redeemed_coupons"]

def token_collection():
    return db["tokens"]