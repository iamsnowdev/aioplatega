from pydantic import BaseModel


class GetQRResponse(BaseModel):
    amount: float
    qr: str