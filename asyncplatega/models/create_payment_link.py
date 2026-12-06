from decimal import Decimal, InvalidOperation
from datetime import datetime, timezone

from pydantic import Field, model_validator, field_validator

from .common import CamelModel
from ..enums import (
    UsageMode,
    PaymentMode,
    PaymentMethod
)


class CreatePaymentLinkRequest(CamelModel):
    name: str | None = Field(default=None, min_length=1, max_length=128)
    description: str | None = Field(default=None, max_length=512)
    usage_mode: UsageMode | None = None
    payment_mode: PaymentMode
    payment_method: PaymentMethod | None = None
    currency: str = "RUB"
    min_amount: str | None = None
    max_amount: str | None = None
    order_id: str | None = Field(default=None, max_length=128)
    payload: str | None = Field(default=None, max_length=2048)
    return_url: str | None = Field(default=None, alias="return", max_length=2048)
    failed_url: str | None = Field(default=None, max_length=2048)
    expires_at: datetime | None = None

    @model_validator(mode="after")
    def check_payment_method(self):
        if self.payment_mode.value == 1 and self.payment_method.value is None:
            raise ValueError("payment_method is required when payment_mode is 1")

        return self


    @staticmethod
    def _parse_amount(value: str, currency: str, field_name: str) -> Decimal:
        if not value.replace(".", "", 1).isdigit() or value.startswith(".") or value.endswith("."):
            raise ValueError(f"{field_name} must be a positive number string with a dot")

        try:
            amount = Decimal(value)
        except InvalidOperation:
            raise ValueError(f"Invalid decimal format for {field_name}: {value}")

        if amount <= 0:
            raise ValueError(f"{field_name} must be greater than 0")

        max_decimals = 8 if currency.upper() == "USDT" else 2

        if "." in value:
            decimals_count = len(value.split(".")[1])
            if decimals_count > max_decimals:
                raise ValueError(
                    f"{field_name} cannot have more than {max_decimals} decimal places for {currency}"
                )

        return amount

    @model_validator(mode="after")
    def validate_amounts(self) -> "CreatePaymentLinkRequest":
        parsed_min: Decimal | None = None
        parsed_max: Decimal | None = None

        if self.min_amount is not None:
            parsed_min = self._parse_amount(self.min_amount, self.currency, "min_amount")

        if self.max_amount is not None:
            parsed_max = self._parse_amount(self.max_amount, self.currency, "max_amount")

        if parsed_min is not None and parsed_max is not None and parsed_max < parsed_min:
            raise ValueError("max_amount cannot be less than min_amount")

        return self


    @field_validator("expires_at")
    @classmethod
    def validate_expires_at(cls, value: datetime | None) -> datetime | None:
        if value is None:
            return None

        if value.tzinfo is None or value.tzinfo.utcoffset(value) is None:
            raise ValueError("expires_at must include timezone information (e.g. '2027-01-31T23:59:59Z')")

        if value <= datetime.now(timezone.utc):
            raise ValueError("expires_at must be a future datetime")

        return value


class CreatePaymentLinkResponse(CamelModel):
    id: str | None = None
    url: str | None = None
    name: str | None = None
    description: str | None = None
    usage_mode: UsageMode | None = None
    payment_mode: PaymentMode | None = None
    payment_method: PaymentMethod | None = None
    currency: str | None = None
    min_amount: str | None = None
    max_amount: str | None = None
    payload: str | None = None
    return_url: str | None = Field(default=None, alias="return")
    failed_url: str | None = None
    order_id: str | None = None
    expires_at: str | None = None
    created_at: str | None = None
    active: bool | None = None
    can_activate: bool | None = None
    revision: str | None = None