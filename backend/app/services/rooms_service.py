import secrets
import string
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models import Room, Invite, InterviewTemplate
from app.schemas.room import RoomCreate
from app.db.models.user import User
from fastapi import HTTPException

class RoomsService:
    @staticmethod
    def generate_join_code(length=6) -> str:
        chars = string.ascii_uppercase + string.digits
        return ''.join(secrets.choice(chars) for _ in range(length))

    @staticmethod
    async def create_room(db: AsyncSession, room_in: RoomCreate, user: User) -> Room:
        # Verify template belongs to org and is published
        q = select(InterviewTemplate).where(
            InterviewTemplate.id == room_in.template_id,
            InterviewTemplate.org_id == user.org_id
        )
        result = await db.execute(q)
        template = result.scalar_one_or_none()
        if not template:
            raise HTTPException(status_code=404, detail="Template not found")
        
        # Generate Code
        code = RoomsService.generate_join_code()
        
        room = Room(
            org_id=user.org_id,
            template_id=template.id,
            join_code=code,
            starts_at=room_in.starts_at,
            ends_at=room_in.ends_at,
            attempt_limit=room_in.attempt_limit,
            settings_json=room_in.settings_json
        )
        db.add(room)
        await db.commit()
        await db.refresh(room)
        return room

    @staticmethod
    async def create_invite(db: AsyncSession, room_id: int, email: str, org_id: int) -> Invite:
        # Verify room ownership
        q = select(Room).where(Room.id == room_id, Room.org_id == org_id)
        result = await db.execute(q)
        room = result.scalar_one_or_none()
        if not room:
            raise HTTPException(status_code=404, detail="Room not found")

        token = secrets.token_urlsafe(32)
        invite = Invite(
            room_id=room.id,
            email=email,
            token=token,
            expires_at=datetime.utcnow() + timedelta(days=7)
        )
        db.add(invite)
        await db.commit()
        await db.refresh(invite)
        return invite
