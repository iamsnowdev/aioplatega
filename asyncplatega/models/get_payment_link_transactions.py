from .common import CamelModel

from ..enums import PaymentMethod


class GetPaymentLinkTransactionsQueries(CamelModel):
    page: int | None = None
    page_size: int | None = None


class GetPaymentLinkTransactionsItem(CamelModel):
    id: str | None = None
    payment_link_id: str | None = None
    amount: float | None = None
    currency: str | None = None
    status: str | None = None
    payment_method: PaymentMethod | None = None
    created_at: str | None = None


class GetPaymentLinkTransactionsResponse(CamelModel):
    items: list[GetPaymentLinkTransactionsItem] | None = None
    total_count: int | None = None
    page: int | None = None
    page_size: int | None = None