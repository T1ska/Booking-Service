from fastapi import Request
from fastapi.responses import JSONResponse
from app.exceptions.booking import AppError
from app.exceptions.booking import (
    UserNotFoundError,
    ResourceNotFoundError,
    ResourceNotActiveError,
    InvalidBookingTimeError,
    BookingConflictError,
)

Errors_dict = {
    UserNotFoundError: [404, "User not found"],
    ResourceNotFoundError: [404, "Resource not found"],
    ResourceNotActiveError: [400, "Resource unavailable"],
    InvalidBookingTimeError: [400, "Start_time must be before end_time"],
    BookingConflictError: [400, "There is already a reservation at this time"],
    }

async def app_error_handler(request: Request, exc: AppError):
    error = Errors_dict.get(type(exc), [500, "An internal server error occurred"])
    return JSONResponse(
        status_code= error[0],
        content= {"detail": error[1]}
    )






