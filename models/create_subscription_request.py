from .common import CamelModel

from .payment_subscription_details import PaymentSubscriptionDetails
from .metadata import Metadata

from ..enums import PaymentMethod


class CreateSubscriptionRequest(CamelModel):
    payment_method: PaymentMethod
    payment_details: PaymentSubscriptionDetails
    description: str
    metadata: Metadata