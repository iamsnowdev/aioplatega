from pydantic import RootModel, Field

from .common import CamelModel


class GetBalancesResponseData(CamelModel):
    amount: float
    frozen_balance: float | None = None
    currency: str


class GetBalancesResponse(RootModel[list[GetBalancesResponseData]]):
    pass