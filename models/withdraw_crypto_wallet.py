from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .common import CamelModel


class WithdrawCryptoWalletHeaders(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    authorization: str = Field(alias="Authorization")
    idempotency_key: str = Field(alias="Idempotency-Key")
    content_type: str = Field(alias="Content-Type")


class WithdrawCryptoWalletRequest(CamelModel):
    wallet_id: str | None = None
    wallet_address: str | None = None
    currency: str | None = None
    network: str
    amount: float
    memo: str | None = None
    payout_method: str = "CRYPTO"

    @model_validator(mode="after")
    def validate_crypto_params(self):
        if bool(self.wallet_id) == bool(self.wallet_address):
            raise ValueError("It is necessary to pass strictly one of the fields: wallet_id or wallet_address")

        if self.wallet_address is not None:
            if self.currency is None:
                self.currency = "USDT"

            if self.network is None:
                raise ValueError("When specifying wallet_address, it is necessary to pass the network")

        if self.memo is not None and self.network != "TON":
            raise ValueError("The memo field is only valid for the TON network")

        return self


class WithdrawCryptoWalletResponse(CamelModel):
    withdrawal_record_id: str
    status: str
    address_masked: str
    currency: str
    network: str
    amount_usdt_debited: float
    native_amount: float
    provider_fee: float