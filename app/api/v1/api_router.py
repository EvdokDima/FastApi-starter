from fastapi import APIRouter
from app.api.v1.endpoints.ping import router as ping
api_router = APIRouter()
api_router.include_router(ping)