from .common import CamelModel


class UpdateSubscriptionRequest(CamelModel):
    amount: float | None = None
    next_charge_at: str | None = None
    interval_unit: int | None = None
    interval_count: int | None = None