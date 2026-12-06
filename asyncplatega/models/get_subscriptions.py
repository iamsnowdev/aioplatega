from pydantic import BaseModel, Field

from .common import CamelModel


class GetSubscriptionsQueries(BaseModel):
    status: str | None = None
    from_date: str | None = Field(default=None, alias="from")
    to: str | None = None
    page: str | None = None
    size: str | None = None


class GetSubscriptionsResponseItem(CamelModel):
    id: str
    status: str
    amount: float
    currency_code: str
    interval_unit: int
    interval_count: int
    trial_period_days: int | None = None
    trial_amount: float | None = None
    next_charge_at: str
    last_charge_at: str
    customer_email: str | None
    description: str
    charges_count: str
    created_at: str


class GetSubscriptionsResponse(CamelModel):
    items: list[GetSubscriptionsResponseItem]
    total: int
    page: int
    size: int