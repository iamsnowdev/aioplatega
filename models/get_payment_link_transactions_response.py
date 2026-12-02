from .common import CamelModel

from.get_payment_link_transactions_items import GetPaymentLinkTransactionsItems


class GetPaymentLinkTransactionsResponse(CamelModel):
    items: list[GetPaymentLinkTransactionsItems] | None = None
    total_count: int | None = None
    page: int | None = None
    page_size: int | None = None