from pydantic import EmailStr

from .common import CamelModel


class Metadata(CamelModel):
    user_email: EmailStr