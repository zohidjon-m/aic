from arq.connections import RedisSettings
from app.core.config import settings
from app.workers.pipelines.process_submission import process_submission_pipeline

async def startup(ctx):
    print("Worker starting...")

async def shutdown(ctx):
    print("Worker getting tired...")

class WorkerSettings:
    functions = [process_submission_pipeline]
    redis_settings = RedisSettings.from_dsn(settings.REDIS_URI)
    on_startup = startup
    on_shutdown = shutdown
