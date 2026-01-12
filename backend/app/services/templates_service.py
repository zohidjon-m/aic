from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.db.models import InterviewTemplate, JobDescription
from app.schemas.template import TemplateCreate, TemplateUpdate
from app.db.models.user import User

class TemplatesService:
    @staticmethod
    async def create_template(db: AsyncSession, template_in: TemplateCreate, user: User) -> InterviewTemplate:
        # Create Job Description first (placeholder for embedding logic later)
        jd = JobDescription(
            org_id=user.org_id,
            raw_text=template_in.job_description.raw_text,
            structured_json={}, # populated by Agent later
            # embedding=... # populated by worker later
        )
        db.add(jd)
        await db.flush()
        
        template = InterviewTemplate(
            org_id=user.org_id,
            role_level=template_in.role_level,
            company_type=template_in.company_type,
            tech_stacks=template_in.tech_stacks,
            config_json=template_in.config_json,
            job_description_id=jd.id,
            version=1,
            status="DRAFT"
        )
        db.add(template)
        await db.commit()
        await db.refresh(template)
        return template

    @staticmethod
    async def get_latest_template_version(db: AsyncSession, org_id: int, template_group_id: int = None) -> InterviewTemplate:
        # Logic for grouping versions would go here. For now, just simplistic retrieval.
        pass

    @staticmethod
    async def publish_template(db: AsyncSession, template_id: int, org_id: int) -> InterviewTemplate:
        q = select(InterviewTemplate).where(
            InterviewTemplate.id == template_id, 
            InterviewTemplate.org_id == org_id
        )
        result = await db.execute(q)
        template = result.scalar_one_or_none()
        if template:
            template.status = "PUBLISHED"
            await db.commit()
            await db.refresh(template)
        return template
