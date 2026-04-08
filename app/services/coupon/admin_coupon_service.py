from fastapi import HTTPException, status
from app.middleware.security import hash_coupon_code
from app.models.coupon_model import Coupon
from app.repository.coupon import admin_coupon_repo
from datetime import datetime

async def create_new_coupon(coupon: Coupon):

    hashed_code = hash_coupon_code(coupon.coupon_code)
    
    existing_coupon = await admin_coupon_repo.get_coupon_by_code(hashed_code)
    if existing_coupon:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Coupon code already exists.")
    

    coupon_data = coupon.model_dump()
    coupon_data["coupon_code"] = hashed_code 
    
    if not coupon_data.get("valid_from"):
        coupon_data["valid_from"] = datetime.utcnow().isoformat()

    await admin_coupon_repo.create_coupon(coupon_data)
    
    return {"message": "Coupon created successfully", "coupon_code": coupon.coupon_code}

async def delete_existing_coupon(coupon_id: str):
    deleted_count = await admin_coupon_repo.delete_coupon(coupon_id)
    if deleted_count == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Coupon not found.")
        
    return {"message": "Coupon deleted successfully"}

async def fetch_all_coupons():
    coupons = await admin_coupon_repo.get_all_coupons()
    for c in coupons:
        c["_id"] = str(c["_id"])
    return coupons

async def fetch_all_redeemed():
    redeemed_data = await admin_coupon_repo.get_all_redeemed_data()
    for r in redeemed_data:
        r["_id"] = str(r["_id"])
    return redeemed_data
