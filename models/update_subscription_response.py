from .common import CamelModel


class UpdateSubscriptionResponse(CamelModel):
    subscription_id: str
    status: str
    amount: float
    next_charge_at: str
    interval_unit: int
    interval_count: int