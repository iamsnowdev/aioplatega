from pydantic import BaseModel, EmailStr, Field

from .common import CamelModel
from ..enums import PaymentStatus


class PaymentWithoutMethodDetails(BaseModel):
    amount: float = Field(gt=0)
    currency: str = "RUB"


class PaymentWithoutMethodMetadata(CamelModel):
    user_email: EmailStr = Field(alias="user_email")
    user_id: str | None = None
    user_name: str | None = None
    client_ip: str | None = None


class CreatePaymentWithoutMethodRequest(CamelModel):
    payment_details: PaymentWithoutMethodDetails
    description: str
    return_url: str = Field(alias="return")
    failed_url: str
    payload: str | None = None
    metadata: PaymentWithoutMethodMetadata


class CreatePaymentWithoutMethodResponse(CamelModel):
    transaction_id: str
    status: PaymentStatus
    url: str
    expires_in: str
    rate: float | None = None