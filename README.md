# Agentic Interview Platform

## Setup

1. **Prerequisites**
   - Docker & Docker Compose
   - Python 3.10+
   - Postgres Client (optional)

2. **Start Infrastructure**
   ```powershell
   docker-compose up -d
   ```

3. **Install Dependencies**
   ```powershell
   cd backend
   pip install -r requirements.txt
   ```

4. **Run Migrations**
   ```powershell
   # Ensure DB is up
   alembic revision --autogenerate -m "Initial"
   alembic upgrade head
   ```

5. **Run API**
   ```powershell
   uvicorn app.main:app --reload
   ```

## Documentation
- [Architecture](docs/architecture.md)
- [Threat Model](docs/threat_model.md)
