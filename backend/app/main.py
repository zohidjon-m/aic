from fastapi import FastAPI
from app.api.v1.api import api_router

from contextlib import asynccontextmanager
from app.core.queue import redis_pool, get_redis_pool
from app.core.config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await get_redis_pool()
    yield
    # Shutdown
    if redis_pool.pool:
        await redis_pool.pool.close()

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan
)

app.include_router(api_router, prefix=settings.API_V1_STR)

from fastapi.responses import RedirectResponse

@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")

@app.get("/health")
def health_check():
    return {"status": "ok"}
