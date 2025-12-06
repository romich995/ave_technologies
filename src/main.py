from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.core.redis import redis_client
from src.api.v1.endpoints import contacts

@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis_client.connect()

    yield

    await redis_client.disconnect()

app = FastAPI(lifespan=lifespan)

app.include_router(contacts.router, prefix="/api/v1")