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
