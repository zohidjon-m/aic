from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app import schemas
from app.core.deps import get_current_employer_user, get_db
from app.db.models.user import User
from app.db.models.room import Room
from app.services.rooms_service import RoomsService

router = APIRouter()

@router.post("/", response_model=schemas.RoomOut)
async def create_room(
    room_in: schemas.RoomCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_employer_user)
) -> Any:
    return await RoomsService.create_room(db, room_in, current_user)

@router.get("/", response_model=List[schemas.RoomOut])
async def list_rooms(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_employer_user)
) -> Any:
    q = select(Room).where(Room.org_id == current_user.org_id)
    result = await db.execute(q)
    return result.scalars().all()

@router.post("/{room_id}/invites", response_model=schemas.InviteOut)
async def create_invite(
    room_id: int,
    invite_in: schemas.InviteCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_employer_user)
) -> Any:
    return await RoomsService.create_invite(db, room_id, invite_in.email, current_user.org_id)
