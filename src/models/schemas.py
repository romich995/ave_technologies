from pydantic import BaseModel
from pydantic_extra_types.phone_numbers import PhoneNumber

class ContactsCreate(BaseModel):
    phone: PhoneNumber
    address: str


class ContactsResponse(ContactsCreate):
    pass


class Address(BaseModel):
    address: str