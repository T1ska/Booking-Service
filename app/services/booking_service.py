from sqlalchemy.orm import Session
from psycopg.errors import ExclusionViolation
from app.db_models.user import User
from app.db_models.resource import Resource
from app.db_models.booking import Booking
from datetime import datetime
from app.exceptions.app import (
    UserNotFoundError,
    ResourceNotFoundError,
    ResourceNotActiveError,
    InvalidBookingTimeError,
    BookingConflictError,
    BookingNotFoundError,
    InvalidBookingDateRangeError,
    BookingAccessDeniedError
)

def check_booking_ownership(current_user, booking):
    if not booking.user_id == current_user.id:
        raise BookingAccessDeniedError()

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

def get_booking_for_user(booking_id, current_user, db: Session):
    booking = get_booking_by_id(booking_id, db)
    check_booking_ownership(current_user, booking)
    return booking

def get_booking_by_id(booking_id: int, db: Session):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if booking is None:
        raise BookingNotFoundError()
    return booking

def get_booking_service(current_user, resource_id, start_from, start_to, limit, offset, sort_order, db: Session):
    if sort_order == "asc":
        sort_expression = Booking.start_time.asc()
    else:
        sort_expression = Booking.start_time.desc()
    if start_from is not None and start_to is not None:
        if start_to <= start_from:
            raise InvalidBookingDateRangeError()
    bookings = db.query(Booking).filter(Booking.user_id == current_user.id).order_by(sort_expression)
    if resource_id is not None:
        bookings = bookings.filter(Booking.resource_id == resource_id)
    if start_from is not None:
        bookings = bookings.filter(Booking.start_time >= start_from)
    if start_to is not None:
        bookings = bookings.filter(Booking.end_time <= start_to)
    return bookings.limit(limit).offset(offset).all()

def create_booking(booking, current_user, db: Session):
    validate_booking(current_user.id, booking.resource_id, booking.start_time, booking.end_time, db)
    new_booking = Booking(
        user_id =  current_user.id,
        resource_id = booking.resource_id,
        start_time = booking.start_time,
        end_time =   booking.end_time
    )
    try:
        db.add(new_booking)
        db.commit()
        db.refresh(new_booking)   
    except ExclusionViolation:
        db.rollback()
        raise BookingConflictError()
    return new_booking

def update_booking(booking_id: int, booking, current_user, db: Session):
    current_booking = get_booking_by_id(booking_id, db)
    check_booking_ownership(current_user, current_booking)
    validate_booking(current_user.id, booking.resource_id, booking.start_time, booking.end_time, db, booking_id)
    try:
        current_booking.resource_id = booking.resource_id
        current_booking.start_time = booking.start_time
        current_booking.end_time = booking.end_time
        db.commit()
        db.refresh(current_booking)
    except ExclusionViolation:
        db.rollback()
        raise BookingConflictError()
    return current_booking

def patch_booking_service(booking_id, booking, current_user, db: Session):
    current_booking = get_booking_by_id(booking_id, db)
    check_booking_ownership(current_user, current_booking)
    booking = booking.model_dump(exclude_unset = True)
    new_resource_id = booking.get("resource_id", current_booking.resource_id)
    new_start_time = booking.get("start_time", current_booking.start_time)
    new_end_time = booking.get("end_time", current_booking.end_time)
    validate_booking(current_user.id, new_resource_id, new_start_time, new_end_time, db, booking_id)
    for key, value in booking.items():
        setattr(current_booking, key, value)
    try:
        db.commit()
        db.refresh(current_booking) 
    except ExclusionViolation:
        db.rollback()
        raise BookingConflictError()  
    return current_booking

def delete_booking_service(booking_id, current_user, db: Session):
    current_booking = get_booking_by_id(booking_id, db)
    check_booking_ownership(current_user, current_booking)
    db.delete(current_booking)
    db.commit()
    return {"message": "Booking deleted"}