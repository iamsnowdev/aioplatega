from pydantic import Field

from .common import CamelModel
from .payment_with_method_details import PaymentWithMethodDetails
from .payment_with_method_metadata import PaymentWithMethodMetadata

from ..enums import PaymentMethod


class CreatePaymentWithMethodRequest(CamelModel):
    payment_method: PaymentMethod
    payment_details: PaymentWithMethodDetails
    description: str
    return_url: str = Field(alias="return")
    failed_url: str
    payload: str | None = None
    order_id: str | None = None
    metadata: PaymentWithMethodMetadata