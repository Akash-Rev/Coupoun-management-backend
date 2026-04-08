from fastapi import APIRouter, Depends
from app.middleware.roles import require_roles
from app.services.coupon import user_coupon_service

router = APIRouter(prefix="/coupon", tags=["User Coupon"])

@router.get("/{coupon_code}", dependencies=[Depends(require_roles("user", "admin"))])
async def get_coupon_details(coupon_code: str):
    return await user_coupon_service.fetch_coupon_details(coupon_code)

@router.post("/{coupon_code}/redeem", dependencies=[Depends(require_roles("user", "admin"))])
async def apply_coupon_code(coupon_code: str, current_user: dict = Depends(require_roles("user", "admin"))):
    return await user_coupon_service.apply_coupon(coupon_code, current_user)
