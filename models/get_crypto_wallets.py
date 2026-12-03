from pydantic import BaseModel, ConfigDict, Field

from .common import CamelModel


class GetCryptoWalletsHeaders(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    authorization: str = Field(alias="Authorization")


class GetCryptoWalletsResponseWallet(CamelModel):
    id: str
    merchant_id: str
    address: str
    currency: str
    network: str
    label: str
    is_active: bool
    created_at: str
    updated_at: str | None = None


class GetCryptoWalletsResponsePagination(CamelModel):
    page: int
    size: int
    total: int


class GetCryptoWalletsResponse(CamelModel):
    wallets_list: list[GetCryptoWalletsResponseWallet] = Field(alias="list")
    pagination: GetCryptoWalletsResponsePagination