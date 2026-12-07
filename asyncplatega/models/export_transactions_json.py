from datetime import datetime

from pydantic import RootModel, Field

from .common import CamelModel
from ..enums import ExportPaymentMethods, PaymentStatus


class ExportTransactionsJSONRequest(CamelModel):
    statuses: list[str] | None = None
    payment_methods: list[ExportPaymentMethods] | None = None
    from_: datetime | None = Field(default=None, alias="from")
    to: str | None = None
    time_zone_id: str | None = None


class ExportTransactionsJSONResponseData(CamelModel):
    record_id: str
    created_at: str
    amount: float
    currency_code: str
    status: PaymentStatus | str
    payment_method: str
    description: str
    payload: str


class ExportTransactionsJSONResponse(RootModel[list[ExportTransactionsJSONResponseData]]):
    pass