import os

ALLOWED_CURRENCIES = {"BRL", "USD"}


def currency() -> str:
    value = os.environ.get("FRETE_CURRENCY")
    if value is None or value not in ALLOWED_CURRENCIES:
        raise RuntimeError("FRETE_CURRENCY must be set to BRL or USD")
    return value
