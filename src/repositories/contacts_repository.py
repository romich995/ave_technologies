from typing import Optional

from pydantic_extra_types.phone_numbers import PhoneNumber

from src.core.config import settings
from src.models.contacts import Contacts
from .base import BaseRepository



class ContactsRepository(BaseRepository[Contacts]):
    def __init__(self):
        super().__init__("phone")
        self.default_ttl = settings.REDIS_TTL

    async def get_by_phone(self, phone: PhoneNumber) -> Optional[Contacts]:
        data = await self._get_json(phone)
        if data:
            return Contacts(**data)

    async def save(self, contacts: Contacts, ttl: Optional[int] = None) -> bool:
        ttl = ttl or self.default_ttl

        return await self._set_json(contacts.phone, contacts.dict(), ttl)

    async def update(self, contacts: Contacts, ttl: Optional[int] = None) -> bool:
        existing = await self.get_by_phone(phone=contacts.phone)

        if not existing:
            return False

        ttl = ttl or await self.get_ttl(contacts.phone) or self.default_ttl

        return await self.save(contacts, ttl)

    async def delete(self, phone: PhoneNumber):
        contacts = await self.get_by_phone(phone)

        if not contacts:
            return False

        return await super().delete(phone)