from fastapi import APIRouter, Depends, HTTPException, Query
from app.database import get_db
from sqlalchemy.orm import Session
from datetime import datetime
from app.db_models.booking import Booking
from app.models.booking import BookingCreate, BookingReturn, BookingPatch, BookingUpdate
from app.services.booking_service import validate_booking

router = APIRouter()

@router.get("/bookings", response_model = list[BookingReturn])
async def get_bookings(user_id: int | None = None, resource_id: int | None = None, start_from: datetime | None = None, start_to: datetime | None = None, 
                       limit: int = Query(100, ge = 1, le = 100), offset: int = Query(0, ge = 0), db:Session = Depends(get_db)):
    if start_from is not None and start_to is not None:
            if start_to <= start_from:
                raise HTTPException(status_code=400, detail="start_from must be earlier than start_to")
    bookings = db.query(Booking).order_by(Booking.id.asc())
    if user_id is not None:
        bookings = bookings.filter(Booking.user_id == user_id)
    if resource_id is not None:
        bookings = bookings.filter(Booking.resource_id == resource_id)
    if start_from is not None:
        bookings = bookings.filter(Booking.start_time >= start_from)
    if start_to is not None:
        bookings = bookings.filter(Booking.start_time <= start_to)
    return bookings.limit(limit).offset(offset).all()


@router.get("/bookings/{booking_id}", response_model = BookingReturn)
async def get_booking_id(booking_id: int, db:Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@router.post("/bookings", response_model = BookingReturn)
async def post_booking(booking: BookingCreate, db: Session = Depends(get_db)):
    validate_booking(booking.user_id, booking.resource_id, booking.start_time, booking.end_time, db)
    new_booking = Booking(
        user_id =  booking.user_id,
        resource_id = booking.resource_id,
        start_time = booking.start_time,
        end_time =   booking.end_time
    )
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    return new_booking

@router.put("/bookings/{booking_id}", response_model = BookingReturn)
async def put_booking(booking_id: int, booking: BookingUpdate, db: Session = Depends(get_db)):
    current_booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if current_booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    validate_booking(booking.user_id, booking.resource_id, booking.start_time, booking.end_time, db, booking_id)
    current_booking.user_id = booking.user_id
    current_booking.resource_id = booking.resource_id
    current_booking.start_time = booking.start_time
    current_booking.end_time = booking.end_time
    db.commit()
    db.refresh(current_booking)
    return current_booking

@router.patch("/bookings/{booking_id}", response_model = BookingReturn)
async def patch_booking(booking_id: int, booking: BookingPatch, db: Session = Depends(get_db)):
    current_booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if current_booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    booking = booking.model_dump(exclude_unset = True)
    new_user_id = booking.get("user_id", current_booking.user_id)
    new_resource_id = booking.get("resource_id", current_booking.resource_id)
    new_start_time = booking.get("start_time", current_booking.start_time)
    new_end_time = booking.get("end_time", current_booking.end_time)
    
    validate_booking(new_user_id, new_resource_id, new_start_time, new_end_time, db, booking_id)
    for key, value in booking.items():
        setattr(current_booking, key, value)
    db.commit()  
    db.refresh(current_booking) 
    return current_booking

@router.delete("/bookings/{booking_id}")
async def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    db.delete(booking)
    db.commit()
    return {"message": "Booking deleted"}
