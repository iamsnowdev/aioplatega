from pydantic import BaseModel, ConfigDict, RootModel, Field

from .common import CamelModel


class GetCardsHeaders(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    authorization: str = Field(alias="Authorization")


class GetCardsResponseData(BaseModel):
    card_id: str
    masked: str
    last4: str
    brand: str
    label: str
    status: str


class GetCardsResponse(RootModel[list[GetCardsResponseData]]):
    pass