from pydantic import EmailStr, Field

from .common import CamelModel
from ..enums import PaymentMethod, PaymentStatus


class PaymentWithMethodDetails(CamelModel):
    amount: float = Field(gt=0)
    currency: str = "RUB"


class PaymentWithMethodMetadata(CamelModel):
    user_email: EmailStr = Field(alias="user_email")
    user_id: str | None = None
    user_name: str | None = None
    client_ip: str | None = None


class CreatePaymentWithMethodRequest(CamelModel):
    payment_method: PaymentMethod
    payment_details: PaymentWithMethodDetails
    description: str
    return_url: str = Field(alias="return")
    failed_url: str
    payload: str | None = None
    metadata: PaymentWithMethodMetadata


class CreatePaymentWithMethodResponse(CamelModel):
    payment_method: str
    transaction_id: str
    redirect: str
    return_url: str | None = Field(default=None, alias="return")
    payment_details: str
    status: PaymentStatus
    expires_in: str
    merchant_id: str
    usdt_rate: float | None = None