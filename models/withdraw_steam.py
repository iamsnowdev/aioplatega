from pydantic import BaseModel, ConfigDict, Field

from .common import CamelModel


class WithdrawSteamHeaders(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    authorization: str = Field(alias="Authorization")
    idempotency_key: str = Field(alias="Idempotency-Key")
    content_type: str  = Field(default="application/json", alias="Content-Type")


class WithdrawSteamRequest(CamelModel):
    steam_account: str
    amount_rub: float
    payout_method: str | None = "STEAM"
    currency_requested: str | None = "RUB"


class WithdrawSteamResponse(CamelModel):
    withdrawal_record_id: str
    status: str
    amount_rub_requested: float
    amount_usdt_debited: float