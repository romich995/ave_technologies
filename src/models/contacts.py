from pydantic import BaseModel
from pydantic_extra_types.phone_numbers import PhoneNumber

class Contacts(BaseModel):
    phone: PhoneNumber
    address: str