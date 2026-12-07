import uuid

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

from .common import CamelModel


class WithdrawSteamHeaders(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    authorization: str = Field(alias="Authorization")
    idempotency_key: str = Field(
        alias="Idempotency-Key",
        default_factory=lambda: str(uuid.uuid4())
    )
    content_type: str  = Field(default="application/json", alias="Content-Type")


class WithdrawSteamRequest(CamelModel):
    steam_account: str = Field(min_length=1, max_length=128)
    amount_rub: float = Field(gt=0)
    payout_method: Literal["STEAM"] = "STEAM"
    currency_requested: Literal["RUB"] = "RUB"

    @field_validator
    @classmethod
    def validate_amount_decimals(cls, value: float) -> float:
        if round(value, 2) != value:
            raise ValueError("amount_rub must have at most 2 decimal places")

        return value


class WithdrawSteamResponse(CamelModel):
    withdrawal_record_id: str
    status: str
    amount_rub_requested: float
    amount_usdt_debited: float