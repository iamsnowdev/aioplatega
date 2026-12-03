from pydantic import BaseModel, ConfigDict, Field, model_validator

from .common import CamelModel


class WithdrawCardHeaders(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    authorization: str = Field(alias="Authorization")
    idempotency_key: str = Field(alias="Idempotency-Key")
    content_type: str  = Field(default="application/json", alias="Content-Type")


class WithdrawCardRequest(CamelModel):
    card_id: str | None = None
    card_number: str | None = None
    label: str | None = None
    amount_rub: int
    payout_method: str = "CARD"
    currency_requested: str = "RUB"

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