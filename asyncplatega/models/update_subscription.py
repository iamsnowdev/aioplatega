from pydantic import model_validator

from .common import CamelModel


class UpdateSubscriptionRequest(CamelModel):
    amount: float | None = None
    next_charge_at: str | None = None
    interval_unit: int | None = None
    interval_count: int | None = None

    @model_validator
    def validate_at_least_one_field(self) -> "UpdateSubscriptionRequest":
        if not self.model_dump(exclude_none=True):
            raise ValueError("At least one field must be provided to update the subscription")
        return self


class UpdateSubscriptionResponse(CamelModel):
    subscription_id: str
    status: str
    amount: float
    next_charge_at: str
    interval_unit: int
    interval_count: int