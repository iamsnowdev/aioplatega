import uuid

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .common import CamelModel


class WithdrawSBPHeaders(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    authorization: str = Field(alias="Authorization")
    idempotency_key: str = Field(
        alias="Idempotency-Key",
        default_factory=lambda: str(uuid.uuid4())
    )
    content_type: str = Field(default="application/json", alias="Content-Type")


class WithdrawSBPRequest(CamelModel):
    sbp_recipient_id: str | None = None
    phone: str | None = None
    bank_id: str | None = None
    amount_rub: float = Field(ge=1000, le=100_000)
    payout_method: Literal["SBP"] = "SBP"
    currency_requested: Literal["RUB"] = "RUB"

    @model_validator(mode="after")
    def validate_recipient(self):
        if bool(self.phone) != bool(self.bank_id):
            raise ValueError("Both phone and bank_id must be provided together")

        if bool(self.sbp_recipient_id) == bool(self.phone):
            raise ValueError("Provide either sbp_recipient_id or (phone and bank_id), not both")

        return self


class WithdrawSBPResponse(CamelModel):
    withdrawal_record_id: str
    status: str
    phone_masked: str
    bank_name: str
    amount_usdt_debited: float
    