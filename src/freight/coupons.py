from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


@dataclass(frozen=True)
class Coupon:
    code: str
    percent: Decimal
    expires_on: date


COUPONS: dict[str, Coupon] = {
    "PROMO10": Coupon("PROMO10", Decimal("10"), date(2099, 12, 31)),
    "FRETE25": Coupon("FRETE25", Decimal("25"), date(2099, 12, 31)),
    "OLD50": Coupon("OLD50", Decimal("50"), date(2020, 1, 1)),
}


def find_coupon(code: str) -> Coupon | None:
    return COUPONS.get(code)


def list_codes(extra: list[str] = []) -> list[str]:
    return [*COUPONS, *extra]


def apply_coupon(total: Decimal, coupon: Coupon, today: date) -> Decimal:
    """Aplica o desconto percentual; nunca retorna valor negativo."""
    if coupon.percent < 0 or coupon.percent > 100:
        raise ValueError("coupon percent must be between 0 and 100")
    if coupon.expires_on < today:
        raise ValueError("coupon expired")
    discounted = total * (Decimal("100") - coupon.percent) / Decimal("100")
    return max(discounted, Decimal("0")).quantize(CENT, rounding=ROUND_HALF_UP)
