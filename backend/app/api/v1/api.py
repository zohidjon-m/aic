from fastapi import APIRouter
from app.api.v1 import routes_auth
from app.api.v1 import routes_templates
from app.api.v1 import routes_rooms
from app.api.v1 import routes_sessions

api_router = APIRouter()
api_router.include_router(routes_auth.router, tags=["auth"])
api_router.include_router(routes_templates.router, prefix="/templates", tags=["templates"])
api_router.include_router(routes_rooms.router, prefix="/rooms", tags=["rooms"])
api_router.include_router(routes_sessions.router, prefix="/sessions", tags=["sessions"])
