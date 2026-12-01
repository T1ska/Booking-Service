from fastapi import APIRouter, Depends, Query
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.database import get_db
from sqlalchemy.orm import Session
from datetime import datetime
from app.db_models.user import User
from app.models.booking import BookingCreate, BookingReturn, BookingPatch, BookingUpdate
from app.models.errors import ErrorReturn
from app.services.booking_service import create_booking, update_booking, patch_booking_service, delete_booking_service, get_booking_service, get_booking_for_user
from app.services.auth_service import get_current_user
from typing import Annotated, Literal

security = HTTPBearer()

router = APIRouter()

def get_current_user_dependency(credentials: Annotated[HTTPAuthorizationCredentials, 
                                Depends(security)], 
                                db: Session = Depends(get_db)):
    return get_current_user(credentials.credentials, db)

@router.get("/bookings", 
            response_model = list[BookingReturn],
            summary="Getting a list of reservations",
            description="When sending a request, you can filter by: resource_id, time interval. Limit the number of results, skip results by offset. Sort by start time.",
            responses={
                400:{
                    "description": "start_from must be earlier than start_to",
                    "model": ErrorReturn},
                401:{
                    "description": "Invalid token",
                    "model": ErrorReturn}
            })
async def get_bookings(current_user: User = Depends(get_current_user_dependency), 
                       resource_id: int | None = Query(None, description="ID of the booked resource"), 
                       start_from: datetime | None = Query(None, description="Lower limit of the booking start time"), 
                       start_to: datetime | None = Query(None, description="The upper limit by which the reservation must be completed"), 
                       limit: int = Query(100, ge = 1, le = 100, description="Number of results returned"), 
                       offset: int = Query(0, ge = 0, description="Number of results skipped"), 
                       sort_order: Literal["asc", "desc"] = Query("asc", description="Sorting of reservations"),
                       db:Session = Depends(get_db)):
    return get_booking_service(current_user, resource_id, start_from, start_to, limit, offset, sort_order, db)

@router.get("/bookings/{booking_id}",
            response_model = BookingReturn,
            summary="Getting a specific reservation",
            description="Users can only retrieve their own bookings.",
            responses={
                401:{
                    "description": "Invalid token",
                    "model": ErrorReturn},
                403:{
                    "description": "Forbidden",
                    "model": ErrorReturn},
                404:{
                    "description": "Booking not found",
                    "model": ErrorReturn}
            })
async def get_booking_id(booking_id: int, 
                         current_user: User = Depends(get_current_user_dependency), 
                         db:Session = Depends(get_db)):
    return get_booking_for_user(booking_id, current_user, db)

@router.post("/bookings", 
            response_model = BookingReturn, 
            summary="Create a new resource reservation", 
            description="The user_id is obtained from the JWT. If the resource is busy during this period or is inactive, the reservation will not be created.",
            responses={
                400:{
                    "description": "Resource unavailable, Start time must be before end time, There is an overlapping reservation.",
                    "model": ErrorReturn},
                404:{
                    "description": "User not found, Resource not found.",
                    "model": ErrorReturn},
                401:{
                    "description": "Invalid token",
                    "model": ErrorReturn}
            })
async def post_booking(booking: BookingCreate, 
                       current_user: User = Depends(get_current_user_dependency), 
                       db: Session = Depends(get_db)):
    return create_booking(booking, current_user, db)

@router.put("/bookings/{booking_id}", 
            response_model = BookingReturn,
            summary="Update a booking",
            description="Users can only update their own bookings.",
            responses={
                400:{
                    "description": "There is an overlapping reservation, Start time must be before end time, Resource not active",
                    "model": ErrorReturn},
                401:{
                    "description": "Invalid token",
                    "model": ErrorReturn},
                403:{
                    "description": "Forbidden",
                    "model": ErrorReturn},
                404:{
                    "description": "Booking not found, Resource not found",
                    "model": ErrorReturn} 
            })
async def put_booking(booking_id: int, 
                      booking: BookingUpdate, 
                      current_user: User = Depends(get_current_user_dependency), 
                      db: Session = Depends(get_db)):
    return update_booking(booking_id, booking, current_user, db)

@router.patch("/bookings/{booking_id}", 
              response_model = BookingReturn,
            summary="Patch a booking",
            description="Users can only update their own bookings. Only the fields provided in the request will be changed.",
            responses={
                400:{
                    "description": "There is an overlapping reservation, Start time must be before end time, Resource not active",
                    "model": ErrorReturn},
                401:{
                    "description": "Invalid token",
                    "model": ErrorReturn},
                403:{
                    "description": "Forbidden",
                    "model": ErrorReturn},
                404:{
                    "description": "Booking not found, Resource not found",
                    "model": ErrorReturn}               
            })
async def patch_booking(booking_id: int, 
                        booking: BookingPatch, 
                        current_user: User = Depends(get_current_user_dependency), 
                        db: Session = Depends(get_db)):
    return patch_booking_service(booking_id, booking, current_user, db)

@router.delete("/bookings/{booking_id}",
            summary="Delete a booking",
            description="Users can only delete their own bookings.",
            responses={
                401:{
                    "description": "Invalid token",
                    "model": ErrorReturn},
                403:{
                    "description": "Forbidden",
                    "model": ErrorReturn},
                404:{
                    "description": "Booking not found",
                    "model": ErrorReturn}               
            })
async def delete_booking(booking_id: int, 
                         current_user: User = Depends(get_current_user_dependency), 
                         db: Session = Depends(get_db)):
    return delete_booking_service(booking_id, current_user, db)
