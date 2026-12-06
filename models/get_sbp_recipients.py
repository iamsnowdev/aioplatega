from pydantic import RootModel

from .common import CamelModel


class GetSBPRecipientsHeaders(CamelModel):
    authorization: str


class GetSBPRecipientsResponseData(CamelModel):
    id: str
    phone_masked: str
    bank_id: str
    bank_name: str
    label: str
    is_active: bool


class GetSBPRecipientsResponse(RootModel[list[GetSBPRecipientsResponseData]]):
    pass