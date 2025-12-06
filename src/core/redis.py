from typing import Optional

import redis.asyncio as redis

from .config import settings


class RedisClient:
    def __init__(self):
        self.redis_client: Optional[redis.Redis] = None

    async def connect(self):
        """Establish Redis connection"""
        self.redis_client = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            db=settings.REDIS_DB,
            password=settings.REDIS_PASSWORD,
            ssl=settings.REDIS_SSL,
            decode_responses=True,
            encoding="utf-8"
        )
        await self.redis_client.ping()

    async def disconnect(self):
        """Close Redis connection"""
        if self.redis_client:
            await self.redis_client.close()

    def get_client(self) -> redis.Redis:
        """Get Redis client instance"""
        if not self.redis_client:
            raise RuntimeError("Redis client not connected")
        return self.redis_client


# Global Redis instance
redis_client = RedisClient()