from fastapi import HTTPException
from app.repository.coupon import user_coupon_repo
from app.middleware.security import hash_coupon_code
from datetime import datetime
from app.models.coupon_model import Redeemed
from app.repository.auth.user_auth_repo import get_user_by_email

async def fetch_coupon_details(coupon_code: str):

    hashed_code = hash_coupon_code(coupon_code)
    coupon_data = await user_coupon_repo.get_coupon_by_code(hashed_code)
    
    if not coupon_data:
        raise HTTPException(status_code=404, detail="Coupon not found.")
    
    if not coupon_data.get("is_active", False):
        raise HTTPException(status_code=400, detail="This coupon is no longer active.")  

    expires_at_str = coupon_data.get("expires_at")
    if expires_at_str:
        try:
            expires_at_date = datetime.fromisoformat(expires_at_str.replace("Z", "+00:00")).replace(tzinfo=None)
            if datetime.utcnow() > expires_at_date:
                await user_coupon_repo.delete_coupon_by_code(hashed_code)
                raise HTTPException(status_code=400, detail="This coupon has expired.")
        except ValueError:
            pass

    if "_id" in coupon_data:
        coupon_data["_id"] = str(coupon_data["_id"])
        
    coupon_data.pop("is_active", None)
    coupon_data.pop("usage_limit", None)
        
    return coupon_data

async def apply_coupon(coupon_code: str, current_user: dict):
    email = current_user["user_id"]
    hashed_code = hash_coupon_code(coupon_code)
    

    coupon_data = await user_coupon_repo.get_coupon_by_code(hashed_code)
    if not coupon_data:
        raise HTTPException(status_code=404, detail="Coupon not found.")
    
    if not coupon_data.get("is_active", False):
        raise HTTPException(status_code=400, detail="This coupon is no longer active.")  

    expires_at_str = coupon_data.get("expires_at")
    if expires_at_str:
        try:
            expires_at_date = datetime.fromisoformat(expires_at_str.replace("Z", "+00:00")).replace(tzinfo=None)
            if datetime.utcnow() > expires_at_date:
                await user_coupon_repo.delete_coupon_by_code(hashed_code)
                raise HTTPException(status_code=400, detail="This coupon has expired.")
        except ValueError:
            pass
        
    already_used = await user_coupon_repo.check_already_redeemed(email, hashed_code)
    if already_used:
        raise HTTPException(status_code=400, detail="You have already redeemed this coupon.")
        

    if coupon_data.get("usage_limit") is not None:
        if coupon_data["usage_limit"] <= 0:
            raise HTTPException(status_code=400, detail="Coupon usage limit reached.")
        
        success = await user_coupon_repo.decrement_usage_limit(hashed_code)
        if not success:
            raise HTTPException(status_code=400, detail="Failed to redeem. Coupon usage limit reached.")
            

    db_user = await get_user_by_email(email)
    actual_user_id = str(db_user["_id"]) if db_user else email
    
    redeem_entry = Redeemed(
        coupon_code=hashed_code,
        user_id=actual_user_id,
        email=email,
        redeemed_at=datetime.utcnow().isoformat()
    )
    await user_coupon_repo.register_redeemed(redeem_entry.model_dump())
    
    return {"message": "Coupon applied successfully!", "discount": coupon_data.get("discount")}


