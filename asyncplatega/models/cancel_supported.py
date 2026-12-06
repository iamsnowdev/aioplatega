from .common import CamelModel


class CancelSupportedResponse(CamelModel):
    supported: bool
    partial_supported: bool
    total_deduct_usdt: float
    penalty_native_amount: float | None = None
    penalty_native_currency: str | None = None
    penalty_usdt: float | None = None
    penalty_conversion_rate: float | None = None
    block_reason: str | None = None