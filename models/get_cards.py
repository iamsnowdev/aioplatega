from pydantic import RootModel

from .common import CamelModel


class GetCardsHeaders(CamelModel):
    authorization: str


class GetCardsResponseData(CamelModel):
    card_id: str
    masked: str
    last4: str
    brand: str
    label: str
    status: str


class GetCardsResponse(RootModel[list[GetCardsResponseData]]):
    pass