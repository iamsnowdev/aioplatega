from pydantic import BaseModel, EmailStr, Field

from .common import CamelModel
from ..enums import PaymentMethod, SubscriptionInterval


class SubscriptionDetails(CamelModel):
    amount: float = Field(ge=1)
    currency: str = "RUB"
    interval: SubscriptionInterval
    interval_count: int = Field(ge=1)
    trial_period_days: int | None = Field(default=None, ge=0)
    trial_amount: int | None = Field(default=None, ge=0)


class SubscriptionMetadata(BaseModel):
    user_email: EmailStr


class CreateSubscriptionRequest(CamelModel):
    payment_method: PaymentMethod
    payment_details: SubscriptionDetails
    description: str
    metadata: SubscriptionMetadata


class CreateSubscriptionResponse(CamelModel):
    payment_method: str
    transaction_id: str
    redirect: str
    status: str
    merchant_id: str