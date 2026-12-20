from fastapi import FastAPI

from routes import length_router, temperature_router, weight_router

app = FastAPI()


app.include_router(length_router)
app.include_router(temperature_router)
app.include_router(weight_router)
