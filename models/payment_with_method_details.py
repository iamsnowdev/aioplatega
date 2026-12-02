from .common import CamelModel


class PaymentWithMethodDetails(CamelModel):
    amount: float
    currency: str = "RUB"