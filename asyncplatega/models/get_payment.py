from pydantic import BaseModel, AliasChoices, Field

from .common import CamelModel
from ..enums import PaymentStatus


class GetPaymentDetails(BaseModel):
    amount: float | None = None
    currency: str | None = None


class GetPaymentResponse(CamelModel):
    id: str | None = None
    status: PaymentStatus | None = None
    payment_details: GetPaymentDetails
    merchant_name: str | None = None
    merchant_id: str | None = Field(
        default=None,
        validation_alias=AliasChoices("mechant_id", "merchant_id")
    )
    comission: float | None = None
    payment_method: str | None = None
    expires_in: str | None = None
    return_url: str | None = Field(default=None, alias="return")
    comission_usdt: float | None = None
    amount_usdt: float | None = None
    qr: str | None = None
    payform_success_url: str | None = None
    payload: str | None = None
    comission_type: int | None = None
    external_id: str | None = None
    description: str | None = None
    is_balance_processed: bool | None = None