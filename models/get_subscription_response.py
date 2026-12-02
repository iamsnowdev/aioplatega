from .common import CamelModel

from .charge_metrics import ChargeMetrics


class GetSubscriptionResponse(CamelModel):
    id: str
    status: str
    cancel_url: str | None = None
    amount: float
    currency_code: str
    interval_unit: str
    interval_count: int
    trial_period_days: int | None = None
    trial_amount: float | None = None
    start_at: str
    next_charge_at: str
    last_charge_at: str
    description: str
    created_at: str
    customer_email: str
    charge_metrics: ChargeMetrics