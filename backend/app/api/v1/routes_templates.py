from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app import schemas
from app.core.deps import get_current_employer_user
from app.db.session import get_db
from app.db.models.user import User
from app.db.models.template import InterviewTemplate
from app.services.templates_service import TemplatesService

router = APIRouter()

@router.post("/", response_model=schemas.TemplateOut)
async def create_template(
    template_in: schemas.TemplateCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_employer_user)
) -> Any:
    return await TemplatesService.create_template(db, template_in, current_user)

@router.get("/", response_model=List[schemas.TemplateOut])
async def list_templates(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_employer_user)
) -> Any:
    q = select(InterviewTemplate).where(InterviewTemplate.org_id == current_user.org_id)
    result = await db.execute(q)
    return result.scalars().all()

@router.put("/{template_id}/publish", response_model=schemas.TemplateOut)
async def publish_template(
    template_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_employer_user)
) -> Any:
    template = await TemplatesService.publish_template(db, template_id, current_user.org_id)
    if not template:
        raise HTTPException(status_code=404, detail="Template not found")
    return template
