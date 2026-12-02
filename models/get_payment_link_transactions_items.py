from .common import CamelModel

from ..enums import PaymentMethod


class GetPaymentLinkTransactionsItems(CamelModel):
    id: str | None = None
    payment_link_id: str | None = None
    amount: float | None = None
    currency: str | None = None
    status: str | None = None
    payment_method: PaymentMethod | None = None
    created_at: str | None = None