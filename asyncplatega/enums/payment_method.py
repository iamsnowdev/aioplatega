from enum import IntEnum


class PaymentMethod(IntEnum):
    SBP_QR = 2
    ERIP = 3
    SUBSCRIPTION = 6
    CARD_ACQUIRING = 11
    INTERNATIONAL_PAYMENT = 12
    CRYPTO = 13
    SBERPAY = 14