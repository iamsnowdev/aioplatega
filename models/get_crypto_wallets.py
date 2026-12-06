from pydantic import Field

from .common import CamelModel


class GetCryptoWalletsHeaders(CamelModel):
    authorization: str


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