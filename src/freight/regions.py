from decimal import Decimal
from enum import StrEnum


class Region(StrEnum):
    NORTH = "north"
    NORTHEAST = "northeast"
    SOUTHEAST = "southeast"
    SOUTH = "south"
    MIDWEST = "midwest"


RATE_PER_KG: dict[Region, Decimal] = {
    Region.NORTH: Decimal("4.50"),
    Region.NORTHEAST: Decimal("3.60"),
    Region.SOUTHEAST: Decimal("2.50"),
    Region.SOUTH: Decimal("2.90"),
    Region.MIDWEST: Decimal("3.01"),
}

BASE_FEE: dict[Region, Decimal] = {
    Region.NORTH: Decimal("18.00"),
    Region.NORTHEAST: Decimal("15.00"),
    Region.SOUTHEAST: Decimal("10.00"),
    Region.SOUTH: Decimal("12.00"),
    Region.MIDWEST: Decimal("12.00"),
}
