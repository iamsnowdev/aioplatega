from pydantic import BaseModel, RootModel, Field

from .common import CamelModel


class GetCardsHeaders(BaseModel):
    authorization: str = Field(alias="Authorization")


class GetCardsResponseData(CamelModel):
    card_id: str
    masked: str
    last4: str
    brand: str
    label: str
    status: str


class GetCardsResponse(RootModel[list[GetCardsResponseData]]):
    pass