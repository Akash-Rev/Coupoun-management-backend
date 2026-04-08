from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.coupon import user_coupon, admin_coupon
from app.routes.auth import user_auth
from app.middleware.lifespan import lifespan


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"Hello": "World"}

app.include_router(user_coupon.router)
app.include_router(user_auth.router)
app.include_router(admin_coupon.router)

