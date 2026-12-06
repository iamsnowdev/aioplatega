from pydantic import BaseModel, EmailStr, Field, model_validator

from .common import CamelModel
from ..enums import PaymentMethod, SubscriptionInterval


class SubscriptionDetails(CamelModel):
    amount: float = Field(ge=1)
    currency: str = "RUB"
    interval: SubscriptionInterval
    interval_count: int = Field(ge=1)
    trial_period_days: int | None = Field(default=None, ge=0)
    trial_amount: float | None = Field(default=None, ge=0)

    @model_validator
    def validate_subscription_details(self) -> "SubscriptionDetails":
        max_counts: dict[SubscriptionInterval, int] = {
            SubscriptionInterval.DAY: 31,
            SubscriptionInterval.WEEK: 4,
            SubscriptionInterval.MONTH: 12,
            SubscriptionInterval.YEAR: 3,
        }
        max_allowed = max_counts[self.interval]

        if self.interval_count > max_allowed:
            raise ValueError(f"interval_count for {self.interval.name} must be between 1 and {max_allowed}, got {self.interval_count}")

        if (self.trial_period_days is None) != (self.trial_amount is None):
            raise ValueError("Both trial_period_days and trial_amount must be provided together")


class SubscriptionMetadata(BaseModel):
    user_email: EmailStr


class CreateSubscriptionRequest(CamelModel):
    payment_method: PaymentMethod = PaymentMethod.SUBSCRIPTION
    payment_details: SubscriptionDetails
    description: str = Field(min_length=1)
    metadata: SubscriptionMetadata


class CreateSubscriptionResponse(CamelModel):
    payment_method: str
    transaction_id: str
    redirect: str
    status: str
    merchant_id: str