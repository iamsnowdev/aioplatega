from pydantic import BaseModel, RootModel, ConfigDict, Field

from .common import CamelModel


class GetSBPBanksHeaders(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    authorization: str = Field(alias="Authorization")


class GetSBPBanksResponseData(CamelModel):
    bank_id: str
    name: str


class GetSBPBanksResponse(RootModel[list[GetSBPBanksResponseData]]):
    pass