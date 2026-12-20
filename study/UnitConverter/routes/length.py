from fastapi import APIRouter, HTTPException

from schemas import UnitRequest

router = APIRouter(prefix="/v1/length", tags=["length"])

METERS_PER_UNIT = {
    "millimeter": 0.001,
    "centimeter": 0.01,
    "meter": 1,
    "kilometer": 1000,
    "inch": 0.0254,
    "foot": 0.3048,
    "yard": 0.9144,
    "mile": 1609.344,
}


@router.post("/")
def length(request: UnitRequest):
    if request.from_unit not in METERS_PER_UNIT:
        raise HTTPException(400, f"Unsupported from_unit: {request.from_unit}")
    if request.to_unit not in METERS_PER_UNIT:
        raise HTTPException(400, f"Unsupported to_unit: {request.to_unit}")

    meters = request.value * METERS_PER_UNIT[request.from_unit]
    result = meters / METERS_PER_UNIT[request.to_unit]

    return {"value": result}
