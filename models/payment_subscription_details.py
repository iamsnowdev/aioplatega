from pydantic import Field

from .common import CamelModel

from ..enums import SubscriptionInterval


class PaymentSubscriptionDetails(CamelModel):
    amount: float = Field(ge=1)
    currency: str = "RUB"
    interval: SubscriptionInterval
    interval_count: int = Field(ge=1)
    trial_period_days: int | None = Field(default=None, ge=0)
    trial_amount: int | None = Field(default=None, ge=0)