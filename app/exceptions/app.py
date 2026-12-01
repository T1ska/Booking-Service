class AppError(Exception):
    pass

class UserNotFoundError(AppError):
    pass

class ResourceNotFoundError(AppError):
    pass

class ResourceNotActiveError(AppError):
    pass

class InvalidBookingTimeError(AppError):
    pass

class BookingConflictError(AppError):
    pass

class InvalidCredentialsError(AppError):
    pass

class InvalidAuthTokenError(AppError):
    pass

class BookingNotFoundError(AppError):
    pass

class InvalidBookingDateRangeError(AppError):
    pass

class BookingAccessDeniedError(AppError):
    pass

class DuplicateEmailError(AppError):
    pass