from app.db.db import coupon_collection, redeemed_collection

async def get_coupon_by_code(coupon_code: str):

    collection = coupon_collection()
    return await collection.find_one({"coupon_code": coupon_code})

async def check_already_redeemed(email: str, hashed_code: str):
    collection = redeemed_collection()
    return await collection.find_one({"email": email, "coupon_code": hashed_code})

async def decrement_usage_limit(hashed_code: str):
    collection = coupon_collection()
    result = await collection.update_one(
        {"coupon_code": hashed_code, "usage_limit": {"$gt": 0}},
        {"$inc": {"usage_limit": -1}}
    )
    return result.modified_count > 0

async def register_redeemed(redeem_data: dict):
    collection = redeemed_collection()
    await collection.insert_one(redeem_data)

async def delete_coupon_by_code(hashed_code: str):
    collection = coupon_collection()
    await collection.delete_one({"coupon_code": hashed_code})
