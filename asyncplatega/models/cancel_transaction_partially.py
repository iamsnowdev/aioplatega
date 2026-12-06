from .common import CamelModel


class CancelTransactionPartiallyResponse(CamelModel):
    transaction_id: str
    accepted: bool
    manual_control_required: bool
    message: str | None = None
    refund_operation_id: str | None = None