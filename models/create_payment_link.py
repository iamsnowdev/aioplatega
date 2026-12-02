from pydantic import Field, model_validator

from .common import CamelModel

from ..enums import (
    UsageMode,
    PaymentMode,
    PaymentMethod
)


class CreatePaymentLinkRequest(CamelModel):
    name: str | None = Field(default=None, max_length=128)
    description: str | None = Field(default=None, max_length=512)
    usage_mode: UsageMode | None = None
    payment_mode: PaymentMode
    payment_method: PaymentMethod | None = None
    currency: str = "RUB"
    min_amount: str | None = None
    max_amount: str | None = None
    order_id: str | None = None
    payload: str | None = None
    return_url: str | None = Field(default=None, alias="return")
    failed_url: str | None = None
    expires_at: str | None = None

    @model_validator(mode="after")
    def check_payment_method(self):
        if self.payment_mode.value == 1 and self.payment_method.value is None:
            raise ValueError("payment_method is required when payment_mode is 1")

        return self


class CreatePaymentLinkResponse(CamelModel):
    id: str | None = None
    url: str | None = None
    name: str | None = None
    description: str | None = None
    usage_mode: UsageMode | None = None
    payment_mode: PaymentMode | None = None
    payment_method: PaymentMethod | None = None
    currency: str | None = None
    min_amount: str | None = None
    max_amount: str | None = None
    payload: str | None = None
    return_url: str | None = Field(default=None, alias="return")
    failed_url: str | None = None
    order_id: str | None = None
    expires_at: str | None = None
    created_at: str | None = None
    active: bool | None = None
    can_activate: bool | None = None
    revision: str | None = None