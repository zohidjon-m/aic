from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app import schemas
from app.core.deps import get_current_user, get_db
from app.db.models.user import User
from app.services.sessions_service import SessionsService

router = APIRouter()

@router.post("/join", response_model=schemas.SessionOut)
async def join_session(
    join_in: schemas.SessionJoin,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    return await SessionsService.join_room(db, join_in, current_user)

@router.post("/{session_id}/start", response_model=schemas.SessionOut)
async def start_session(
    session_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    return await SessionsService.start_session(db, session_id, current_user)

@router.get("/{session_id}", response_model=schemas.SessionState)
async def get_session_state(
    session_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    return await SessionsService.get_full_state(db, session_id, current_user.id)

@router.post("/{session_id}/submit")
async def submit_step(
    session_id: int,
    submit_in: schemas.StepSubmit,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    job_id = await SessionsService.submit_step(db, session_id, submit_in, current_user)
    return {"job_id": job_id, "status": "processing"}
