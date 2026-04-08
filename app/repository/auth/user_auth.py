from app.models.user_model import *
from app.db.db import user_collection
from typing import Dict

users = user_collection()

async def UserResgister(users: Dict):

    result  = users.insert_one(users)
    return result




