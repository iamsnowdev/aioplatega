import uuid

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .common import CamelModel


class WithdrawCardHeaders(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    authorization: str = Field(alias="Authorization")
    idempotency_key: str = Field(
        alias="Idempotency-Key",
        default_factory=lambda: str(uuid.uuid4())
    )
    content_type: str  = Field(default="application/json", alias="Content-Type")


class WithdrawCardRequest(CamelModel):
    card_id: str | None = None
    card_number: str | None = Field(default=None, pattern=r"^\d{16}$")
    label: str | None = None
    amount_rub: int = Field(ge=1000, le=100_000)
    payout_method: Literal["CARD"] = "CARD"
    currency_requested: Literal["RUB"] = "RUB"

    @model_validator(mode="after")
    def validate_card_source(self):
        if bool(self.card_id) == bool(self.card_number):
            raise ValueError("It is necessary to pass strictly one of the fields: card_id or card_number")

        return self


class WithdrawCardResponse(CamelModel):
    withdrawal_record_id: str
    status: str
    card_masked: str
    amount_usdt_debited: float