from fastapi import APIRouter, HTTPException

from schemas import UnitRequest

router = APIRouter(prefix="/v1/temperature", tags=["temperature"])


@router.post("/")
def temperature(request: UnitRequest):
    match request.from_unit:
        case "celsius":
            celsius = request.value
        case "fahrenheit":
            celsius = (request.value - 32) * 5 / 9
        case "kelvin":
            celsius = request.value - 273.15
        case _:
            raise HTTPException(400, f"Unsupported from_unit: {request.from_unit}")

    match request.to_unit:
        case "celsius":
            result = celsius
        case "fahrenheit":
            result = celsius * 9 / 5 + 32
        case "kelvin":
            result = celsius + 273.15
        case _:
            raise HTTPException(400, f"Unsupported to_unit: {request.to_unit}")

    return {"value": result}
