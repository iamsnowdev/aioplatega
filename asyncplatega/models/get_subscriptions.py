from pydantic import Field

from .common import CamelModel


class GetSubscriptionsResponse(CamelModel):
    status: str | None = None
    from_date: str | None = Field(default=None, alias="from")
    to: str | None = None
    page: str | None = None
    size: str | None = None