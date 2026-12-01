#psql -U postgres -d booking_service
# python -m uvicorn main:app --reload
from fastapi import FastAPI
from app.routers.users import router as router_users
from app.routers.resource import router as router_resources
from app.routers.booking import router as router_bookings
from app.routers.auth import router as router_auth
from app.exceptions.handlers import app_error_handler
from app.exceptions.app import AppError

app = FastAPI()
app.include_router(router_users)
app.include_router(router_resources)
app.include_router(router_bookings)
app.include_router(router_auth)
app.add_exception_handler(AppError, app_error_handler)


@app.get("/")
async def root():
    return {"message": "Booking Service is running!"}   