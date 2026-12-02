from .common import CamelModel


class ChargeMetrics(CamelModel):
    charges_total: int
    charges_success: int
    charges_failes: int
    total_amount: int
    last_charge_at: str
    next_charge_at: str