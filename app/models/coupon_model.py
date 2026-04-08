from pydantic import BaseModel
from typing import Dict, Optional

class Coupon(BaseModel):
    coupon_code: str
    discount: int
    description: Optional[str] = None
    platform: str
    category: list
    min_purchase: Optional[int]
    valid_from: Optional[str] = None
    expires_at: str
    usage_limit: Optional[int] = None
    is_active : bool 


class Redeemed(BaseModel):
    coupon_code: str
    user_id: str
    email: str
    redeemed_at: str


