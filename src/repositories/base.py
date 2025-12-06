from abc import ABC, abstractmethod
from typing import Generic, TypeVar, Optional, List, Any, Dict
from src.core.redis import redis_client
import json
import pickle

T = TypeVar('T')


class BaseRepository(ABC, Generic[T]):
    def __init__(self, namespace: str = ""):
        self.namespace = namespace
        self.redis = redis_client.get_client()

    def _make_key(self, key: str) -> str:
        """Create namespaced key"""
        return f"{self.namespace}:{key}" if self.namespace else key

    async def _set_json(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """Store JSON serializable data"""
        serialized = json.dumps(value)
        result = await self.redis.set(self._make_key(key), serialized, ex=ttl)
        return bool(result)

    async def _get_json(self, key: str) -> Optional[Any]:
        """Retrieve JSON data"""
        data = await self.redis.get(self._make_key(key))
        if data:
            return json.loads(data)
        return None

    async def _set_pickle(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """Store pickled data (for complex objects)"""
        serialized = pickle.dumps(value)
        result = await self.redis.set(self._make_key(key), serialized, ex=ttl)
        return bool(result)

    async def _get_pickle(self, key: str) -> Optional[Any]:
        """Retrieve pickled data"""
        data = await self.redis.get(self._make_key(key))
        if data:
            return pickle.loads(data)
        return None

    async def delete(self, key: str) -> bool:
        """Delete a key"""
        result = await self.redis.delete(self._make_key(key))
        return bool(result)

    async def exists(self, key: str) -> bool:
        """Check if key exists"""
        result = await self.redis.exists(self._make_key(key))
        return bool(result)

    async def expire(self, key: str, ttl: int) -> bool:
        """Set expiration for a key"""
        return await self.redis.expire(self._make_key(key), ttl)

    async def get_ttl(self, key: str) -> int:
        """Get remaining TTL for a key"""
        return await self.redis.ttl(self._make_key(key))


    @abstractmethod
    async def save(self, item: T, ttl: Optional[int] = None) -> bool:
        """Save item"""
        pass