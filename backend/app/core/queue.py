from arq.connections import ArqRedis, create_pool
from arq.connections import RedisSettings
from app.core.config import settings
from typing import Optional

class RedisPool:
    pool: Optional[ArqRedis] = None

redis_pool = RedisPool()

async def get_redis_pool() -> ArqRedis:
    if not redis_pool.pool:
         redis_pool.pool = await create_pool(RedisSettings.from_dsn(settings.REDIS_URI))
    return redis_pool.pool
