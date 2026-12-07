from datetime import datetime

from pydantic import BaseModel, Field

from .common import CamelModel
from ..enums import ExportPaymentMethods


class ExportTransactionsExcelRequest(CamelModel):
    statuses: list[str] | None = None
    payment_methods: list[ExportPaymentMethods] | None = None
    from_: datetime | None = Field(default=None, alias="from")
    to: datetime | None = None
    time_zone_id: str | None = None


class ExportTransactionsExcelResponse(BaseModel):
    url: str