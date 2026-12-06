from pydantic import Field

from .common import CamelModel
from ..enums import ExportPaymentMethods


class ExportTransactionsJSONRequest(CamelModel):
    statuses: list[str] | None = None
    payment_methods: ExportPaymentMethods | None = None
    from_: str = Field(alias="from")
    to: str
    time_zone_id: str | None = None