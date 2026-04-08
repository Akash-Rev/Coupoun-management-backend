from fastapi import APIRouter, status, Depends
from app.middleware.roles import require_roles
from app.models.coupon_model import Coupon
from app.services.coupon import admin_coupon_service

router = APIRouter(prefix="/admin/coupon", tags=["Admin Coupon"])

@router.post("/", status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_roles("admin"))])
async def create_coupon(coupon: Coupon):
    return await admin_coupon_service.create_new_coupon(coupon)

@router.delete("/{coupon_id}", status_code=status.HTTP_200_OK, dependencies=[Depends(require_roles("admin"))])
async def delete_coupon(coupon_id: str):
    return await admin_coupon_service.delete_existing_coupon(coupon_id)

@router.get("/", status_code=status.HTTP_200_OK, dependencies=[Depends(require_roles("admin"))])
async def read_all_coupons():
    return await admin_coupon_service.fetch_all_coupons()

@router.get("/redeemed/all", status_code=status.HTTP_200_OK, dependencies=[Depends(require_roles("admin"))])
async def read_all_redeemed_history():
    return await admin_coupon_service.fetch_all_redeemed()

