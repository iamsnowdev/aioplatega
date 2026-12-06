from pydantic import RootModel

from .common import CamelModel


class GetSBPBanksHeaders(CamelModel):
    authorzation: str


class GetSBPBanksResponseData(CamelModel):
    bank_id: str
    name: str


class GetSBPBanksResponse(RootModel[list[GetSBPBanksResponseData]]):
    pass