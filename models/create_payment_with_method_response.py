from pydantic import Field

from .common import CamelModel

from ..enums import (
    PaymentMethod,
    PaymentStatus
)


class CreatePaymentWithMethodResponse(CamelModel):
    payment_method: str
    transaction_id: str
    redirect: str
    return_url: str | None = Field(alias="return")
    payment_details: str
    status: PaymentStatus