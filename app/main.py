
from fastapi import FastAPI

from app.modules.users.router import router as user_router
from app.modules.roles.router import router as role_router

app = FastAPI(
    title="DigiBank Core",
    description="API de gestion bancaire digitale",
    version="1.0.0"
)

app.include_router(role_router)
app.include_router(user_router)
