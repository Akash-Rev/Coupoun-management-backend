from pydantic import BaseModel
from typing import optional , Dict 

class CreateCoupon(BaseModel):
    Coupon_code : str
    discount_percentage : int
    platform : str
    category: list[str]
    expire_at: str
    is_active : bool

class UpdateCoupon(BaseModel):
    Coupon_code : optional[str] = None
    discount_percentage : optional[int] = None
    category: category[list[str]] = None
    platform : optional[str] = None
    expire_at: optional[str] = None
    is_active : optional[bool] = None

    