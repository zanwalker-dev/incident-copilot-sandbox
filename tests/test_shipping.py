from decimal import Decimal

import pytest

from freight.regions import BASE_FEE, RATE_PER_KG, Region
from freight.settings import currency
from freight.shipping import calculate_shipping


def test_every_region_has_rate_and_fee() -> None:
    for region in Region:
        assert region in RATE_PER_KG
        assert region in BASE_FEE


def test_basic_calculation() -> None:
    expected = BASE_FEE[Region.SOUTHEAST] + RATE_PER_KG[Region.SOUTHEAST] * Decimal("10")
    assert calculate_shipping(Decimal("10"), Region.SOUTHEAST) == expected.quantize(Decimal("0.01"))


def test_exactly_30kg_has_no_surcharge() -> None:
    base = BASE_FEE[Region.SOUTH] + RATE_PER_KG[Region.SOUTH] * Decimal("30")
    assert calculate_shipping(Decimal("30"), Region.SOUTH) == base.quantize(Decimal("0.01"))


def test_heavy_band_adds_15_percent() -> None:
    base = BASE_FEE[Region.NORTH] + RATE_PER_KG[Region.NORTH] * Decimal("31")
    expected = (base * Decimal("1.15")).quantize(Decimal("0.01"))
    assert calculate_shipping(Decimal("31"), Region.NORTH) == expected


def test_rounds_half_up() -> None:
    # 12.00 + 3.01 * 0.5 = 13.505 -> 13.51 (half-even daria 13.50)
    assert calculate_shipping(Decimal("0.5"), Region.MIDWEST) == Decimal("13.51")


@pytest.mark.parametrize("weight", [Decimal("0"), Decimal("-1")])
def test_non_positive_weight_rejected(weight: Decimal) -> None:
    with pytest.raises(ValueError):
        calculate_shipping(weight, Region.NORTHEAST)


def test_result_has_two_decimal_places() -> None:
    result = calculate_shipping(Decimal("3.333"), Region.NORTHEAST)
    assert result == result.quantize(Decimal("0.01"))


def test_currency_from_env() -> None:
    assert currency() == "BRL"


def test_currency_missing_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("FRETE_CURRENCY", raising=False)
    with pytest.raises(RuntimeError):
        currency()


def test_currency_invalid_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("FRETE_CURRENCY", "EUR")
    with pytest.raises(RuntimeError):
        currency()


def test_currency_usd_accepted(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("FRETE_CURRENCY", "USD")
    assert currency() == "USD"


@pytest.mark.parametrize(
    ("region", "expected"),
    [
        (Region.NORTH, Decimal("60.00")),
        (Region.NORTHEAST, Decimal("51.00")),
        (Region.SOUTHEAST, Decimal("35.00")),
        (Region.SOUTH, Decimal("41.00")),
        (Region.MIDWEST, Decimal("42.10")),
    ],
)
def test_literal_price_for_10kg_per_region(region: Region, expected: Decimal) -> None:
    assert calculate_shipping(Decimal("10"), region) == expected
