from fastapi import APIRouter, HTTPException

from schemas import UnitRequest

router = APIRouter(prefix="/v1/weight", tags=["weight"])

WEIGHT_PER_UNIT = {
    "milligram": 0.000001,
    "gram": 0.001,
    "kilogram": 1,
    "ounce": 0.028349523125,
    "pound": 0.45359237,
}


@router.post("/")
def weight(request: UnitRequest):
    if request.from_unit not in WEIGHT_PER_UNIT:
        raise HTTPException(400, f"Unsupported from_unit: {request.from_unit}")
    if request.to_unit not in WEIGHT_PER_UNIT:
        raise HTTPException(400, f"Unsupported to_unit: {request.to_unit}")

    kilograms = request.value * WEIGHT_PER_UNIT[request.from_unit]
    result = kilograms / WEIGHT_PER_UNIT[request.to_unit]

    return {"value": result}
