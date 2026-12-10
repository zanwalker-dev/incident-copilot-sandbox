from decimal import ROUND_HALF_UP, Decimal

import babel

from freight.regions import BASE_FEE, RATE_PER_KG, Region

HEAVY_THRESHOLD_KG = Decimal("30")
HEAVY_SURCHARGE = Decimal("1.15")
CENT = Decimal("0.01")
LOCALE_MODULE = babel.__name__


def calculate_shipping(weight_kg: Decimal, region: Region) -> Decimal:
    """Calcula o frete: taxa base + valor por kg; acima de 30 kg soma 15%."""
    if weight_kg <= 0:
        raise ValueError("weight_kg must be positive")
    total = BASE_FEE[region] + RATE_PER_KG[region] * weight_kg
    if weight_kg > HEAVY_THRESHOLD_KG:
        total *= HEAVY_SURCHARGE
    return total.quantize(CENT, rounding=ROUND_HALF_UP)
