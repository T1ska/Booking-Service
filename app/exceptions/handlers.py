from fastapi import Request
from fastapi.responses import JSONResponse
from app.exceptions.app import AppError
from app.exceptions.app import (
    UserNotFoundError,
    ResourceNotFoundError,
    ResourceNotActiveError,
    InvalidBookingTimeError,
    BookingConflictError,
    InvalidCredentialsError,
    InvalidAuthTokenError,
    BookingNotFoundError,
    InvalidBookingDateRangeError ,
    BookingAccessDeniedError,
    DuplicateEmailError
)

Errors_dict = {
    UserNotFoundError: [404, "User not found"],
    ResourceNotFoundError: [404, "Resource not found"],
    ResourceNotActiveError: [400, "Resource unavailable"],
    InvalidBookingTimeError: [400, "Start_time must be before end_time"],
    BookingConflictError: [400, "There is already a reservation at this time"],
    InvalidCredentialsError: [401, "Incorrect credentials"],
    InvalidAuthTokenError: [401, "Invalid token"],
    BookingNotFoundError: [404, "Booking not found"],
    InvalidBookingDateRangeError: [400, "start_from must be earlier than start_to"],
    BookingAccessDeniedError: [403, "Forbidden"],
    DuplicateEmailError: [400, "This email already exists"]
    }

async def app_error_handler(request: Request, exc: AppError):
    error = Errors_dict.get(type(exc), [500, "An internal server error occurred"])
    return JSONResponse(
        status_code= error[0],
        content = {
            "error": type(exc).__name__,
            "message": error[1]
            })






