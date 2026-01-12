from datetime import datetime
import random
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from fastapi import HTTPException
from app.db.models import Session, Room, User, InterviewTemplate, Step, Submission
from app.schemas.session import SessionJoin, StepSubmit
from app.db.models.session import Session as SessionModel
from app.core.queue import get_redis_pool
from app.workers.pipelines.process_submission import process_submission_pipeline

class SessionsService:
    @staticmethod
    async def join_room(db: AsyncSession, join_in: SessionJoin, user: User) -> SessionModel:
        # 1. Validate Room
        q = select(Room).where(Room.join_code == join_in.join_code)
        result = await db.execute(q)
        room = result.scalar_one_or_none()
        if not room:
            raise HTTPException(status_code=404, detail="Room not found")
            
        # 2. Check Expiry
        if room.ends_at and room.ends_at < datetime.utcnow():
            raise HTTPException(status_code=400, detail="Room has expired")
            
        # 3. Check Attempts
        q_sessions = select(SessionModel).where(
            SessionModel.room_id == room.id, 
            SessionModel.candidate_user_id == user.id
        )
        result = await db.execute(q_sessions)
        sessions = result.scalars().all()
        if len(sessions) >= room.attempt_limit:
             raise HTTPException(status_code=400, detail="Attempt limit reached")
        
        # 4. Snapshot Template Config
        q_template = select(InterviewTemplate).where(InterviewTemplate.id == room.template_id)
        result = await db.execute(q_template)
        template = result.scalar_one_or_none()
        
        # 5. Create Session
        seed = random.randint(0, 1000000)
        session = SessionModel(
            room_id=room.id,
            candidate_user_id=user.id,
            status="CREATED",
            spec_snapshot_json={
                "template_config": template.config_json,
                # In real app, we would deep copy rubric and JD here too
            },
            seed=seed
        )
        db.add(session)
        await db.commit()
        await db.refresh(session)
        return session

    @staticmethod
    async def start_session(db: AsyncSession, session_id: int, user: User) -> SessionModel:
        session = await SessionsService.get_session(db, session_id, user.id)
        if session.status != "CREATED":
            raise HTTPException(status_code=400, detail="Session already started")
            
        session.status = "IN_PROGRESS"
        session.started_at = datetime.utcnow()
        
        # MOCK: Create first step immediately (in real app, this would be an Agent call)
        # For Milestone 4, we just create a dummy step.
        first_step = Step(
            session_id=session.id,
            index=1,
            type="TEXT",
            content_json={"question": "Welcome! Please describe your experience with Python."},
            status="READY"
        )
        db.add(first_step)
        await db.flush()
        
        session.current_step_id = first_step.id
        await db.commit()
        await db.refresh(session)
        return session

    @staticmethod
    async def submit_step(db: AsyncSession, session_id: int, submit: StepSubmit, user: User) -> int:
        session = await SessionsService.get_session(db, session_id, user.id)
        if session.status != "IN_PROGRESS":
            raise HTTPException(status_code=400, detail="Session is not in progress")
        
        current_step_id = session.current_step_id
        if not current_step_id:
             raise HTTPException(status_code=400, detail="No active step")
        
        step = await db.get(Step, current_step_id)
        if step.status != "READY":
             raise HTTPException(status_code=400, detail="Step already submitted")
             
        # Record Submission
        submission = Submission(
            step_id=step.id,
            annotated_content=submit.content,
            language=submit.language,
            metadata_json=submit.metadata
        )
        db.add(submission)
        
        step.status = "SUBMITTED"
        session.status = "PROCESSING" # Wait for async worker
        
        await db.commit()
        
        # Enqueue Async Job
        redis = await get_redis_pool()
        job = await redis.enqueue_job("process_submission_pipeline", session_id, step.id, submission.id)
        
        return job.job_id

    @staticmethod
    async def get_session(db: AsyncSession, session_id: int, user_id: int) -> SessionModel:
        q = select(SessionModel).where(
            SessionModel.id == session_id, 
            SessionModel.candidate_user_id == user_id
        )
        result = await db.execute(q)
        session = result.scalar_one_or_none()
        if not session:
            raise HTTPException(status_code=404, detail="Session not found")
        return session

    @staticmethod
    async def get_full_state(db: AsyncSession, session_id: int, user_id: int) -> dict:
        session = await SessionsService.get_session(db, session_id, user_id)
        
        # Load steps
        q_steps = select(Step).where(Step.session_id == session.id).order_by(Step.index)
        result = await db.execute(q_steps)
        steps = result.scalars().all()
        
        current_step = None
        if session.current_step_id:
            current_step = next((s for s in steps if s.id == session.current_step_id), None)
            
        return {
            "id": session.id,
            "room_id": session.room_id,
            "status": session.status,
            "started_at": session.started_at,
            "finished_at": session.finished_at,
            "current_step_id": session.current_step_id,
            "current_step": current_step,
            "steps": steps
        }
