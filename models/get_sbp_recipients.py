from pydantic import BaseModel, RootModel, ConfigDict, Field

from .common import CamelModel


class GetSBPRecipientsHeaders(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    authorization: str = Field(alias="Authorization")


class GetSBPRecipientsResponseData(CamelModel):
    id: str
    phone_masked: str
    bank_id: str
    bank_name: str
    label: str
    is_active: bool


class GetSBPRecipientsResponse(RootModel[list[GetSBPRecipientsResponseData]]):
    pass