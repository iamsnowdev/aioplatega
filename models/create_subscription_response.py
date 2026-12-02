from .common import CamelModel


class CreateSubscriptionResponse(CamelModel):
    payment_method: str
    transaction_id: str
    redirect: str
    status: str
    merchant_id: str