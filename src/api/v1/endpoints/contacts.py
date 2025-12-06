from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic_extra_types.phone_numbers import PhoneNumber

from src.dependencies import get_contacts_repository
from src.repositories.contacts_repository import ContactsRepository
from src.models.schemas import Address, ContactsResponse, ContactsCreate
from src.models.contacts import Contacts

router = APIRouter(prefix="/contacts")

@router.get("/phones/{phone}/address", response_model=Address)
async def get_address_by_phone(
        phone: PhoneNumber,
        repo: Annotated[ContactsRepository, Depends(get_contacts_repository)]
):
    contacts = await repo.get_by_phone(phone)

    if not contacts:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Address not found")

    return Address(**contacts.dict())

@router.post("", response_model=ContactsResponse, status_code=status.HTTP_201_CREATED)
async def create_contacts(
        contacts: ContactsCreate,
        repo: Annotated[ContactsRepository, Depends(get_contacts_repository)]
    ):
    contacts = Contacts(**contacts.dict())
    if await repo.exists(contacts.phone):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Contacts already exist")

    saved = await repo.save(contacts)

    if saved:
        return ContactsResponse(**contacts.dict())

    raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Error during of saving contacts")

@router.put("/phones/{phone}", response_model=Address, status_code=status.HTTP_200_OK)
async def update_contacts(
        phone: PhoneNumber,
        address: Address,
        repo: Annotated[ContactsRepository, Depends(get_contacts_repository)]
):
    contacts = Contacts(phone=phone, address=address.address)

    existed = await repo.update(contacts)

    if not existed:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phone not found")

    return address

@router.delete("/phones/{phone}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_contacts(
        phone: PhoneNumber,
        repo: Annotated[ContactsRepository, Depends(get_contacts_repository)]
):
    existed = await repo.delete(phone=phone)

    if not existed:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)