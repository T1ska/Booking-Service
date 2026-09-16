from sqlalchemy.orm import Session
from app.db_models.user import User
from app.db_models.resource import Resource
from app.db_models.booking import Booking
from datetime import datetime
from app.exceptions.booking import (
    UserNotFoundError,
    ResourceNotFoundError,
    ResourceNotActiveError,
    InvalidBookingTimeError,
    BookingConflictError,
)

def validate_booking(user_id: int, resource_id: int, start_time: datetime, end_time: datetime, db: Session, booking_id: int | None = None):
    user = db.query(User).filter(User.id == user_id).first()
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if user is None:
        raise UserNotFoundError()
    if resource is None:
        raise ResourceNotFoundError()
    if not resource.is_active:
        raise ResourceNotActiveError()
    if start_time >= end_time:
        raise InvalidBookingTimeError()
    existing_booking = db.query(Booking).filter(
        Booking.resource_id == resource_id,
        Booking.start_time < end_time,
        Booking.end_time > start_time
    )

    if booking_id is not None:
        existing_booking = existing_booking.filter(
            Booking.id != booking_id
        )

    existing_booking = existing_booking.first()

    if existing_booking is not None:
        raise BookingConflictError()


