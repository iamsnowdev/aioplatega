from pydantic import Field

from .common import CamelModel
from ..enums import (
    UsageMode,
    PaymentMode,
    PaymentMethod
)


class DeactivatePaymentLinkRequest(CamelModel):
    expected_revision: str


class DeactivatePaymentLinkResponse(CamelModel):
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
    transactions_count: int | None = None
    administrative_block: bool | None = None
    archived_at: str | None = None
    consumed_at: str | None = None
    consumed_transaction_id: str | None = None