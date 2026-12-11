from datetime import date
from decimal import Decimal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from freight.coupons import apply_coupon, find_coupon
from freight.regions import Region
from freight.settings import currency
from freight.shipping import calculate_shipping

app = FastAPI(title="freight")


class QuoteRequest(BaseModel):
    weight_kg: Decimal = Field(gt=0)
    region: Region
    coupon_code: str | None = None


class QuoteResponse(BaseModel):
    total: Decimal
    currency: str


@app.post("/quote")
def quote(request: QuoteRequest) -> QuoteResponse:
    total = calculate_shipping(request.weight_kg, request.region)
    if request.coupon_code is not None:
        coupon = find_coupon(request.coupon_code.strip().lower())
        if coupon is None:
            raise HTTPException(status_code=404, detail="coupon not found")
        try:
            total = apply_coupon(total, coupon, date.today())
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
    return QuoteResponse(total=total, currency=currency())
