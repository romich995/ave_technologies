from typing import Generator

from src.repositories.contacts_repository import ContactsRepository

def get_contacts_repository() -> Generator:
    repo = ContactsRepository()
    try:
        yield repo
    finally:
        pass