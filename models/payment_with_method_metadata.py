from pydantic import EmailStr, Field

from .common import CamelModel


class PaymentWithMethodMetadata(CamelModel):
    user_email: EmailStr = Field(alias="user_email")
    user_id: str | None = None
    user_name: str | None = None