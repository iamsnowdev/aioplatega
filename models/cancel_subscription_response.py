from .common import CamelModel


class CancelSubscriptionResponse(CamelModel):
    subscription_id: str
    status: str