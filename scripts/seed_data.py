import asyncio
from app.db.session import AsyncSessionLocal
from app.db.models import Organization, User, UserRole, InterviewTemplate
from sqlalchemy import select

async def seed():
    async with AsyncSessionLocal() as session:
        # Check if exists
        result = await session.execute(select(Organization).where(Organization.slug == "demo-corp"))
        if result.scalar_one_or_none():
            print("Already seeded.")
            return

        # Org
        org = Organization(name="Demo Corp", slug="demo-corp")
        session.add(org)
        await session.flush()
        
        # User
        admin = User(
            email="admin@demo.com", 
            hashed_password="hashed_secret", # Helper to hash needed
            full_name="Admin User",
            role=UserRole.EMPLOYER_ADMIN,
            organization=org
        )
        session.add(admin)
        
        # Template
        template = InterviewTemplate(
            org_id=org.id,
            role_level="senior",
            company_type="startup",
            tech_stacks=["python", "fastapi"],
            config_json={"duration_minutes": 60},
            status="PUBLISHED"
        )
        session.add(template)
        
        await session.commit()
        print("Seeded successfully.")

if __name__ == "__main__":
    asyncio.run(seed())
