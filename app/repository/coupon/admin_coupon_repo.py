from app.db.db import coupon_collection, redeemed_collection
from bson import ObjectId

async def get_coupon_by_code(coupon_code: str):

    collection = coupon_collection()
    return await collection.find_one({"coupon_code": coupon_code})

async def create_coupon(coupon_data: dict):

    collection = coupon_collection()
    
    result = await collection.insert_one(coupon_data)
    return result.inserted_id

async def delete_coupon(coupon_id: str):
    collection = coupon_collection()
    result = await collection.delete_one({"_id": ObjectId(coupon_id)})
    return result.deleted_count

async def get_all_coupons():
    collection = coupon_collection()
    cursor = collection.find({})
    return await cursor.to_list(length=None)

async def get_all_redeemed_data():
    collection = redeemed_collection()
    cursor = collection.find({})
    return await cursor.to_list(length=None)
