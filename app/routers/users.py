from fastapi import APIRouter, Depends, Query
from app.database import get_db
from sqlalchemy.orm import Session
from app.models.user import UserCreate, UserChange, UserReturn
from app.models.booking import BookingReturn
from app.models.errors import ErrorReturn
from app.services.user_service import create_user, get_user_by_id, get_users_service, update_user, patch_user_service, delete_user_service, get_users_booking_service


router = APIRouter()


@router.get("/users", 
            response_model = list[UserReturn],
            summary="Get a list of users",
            description="Returns a paginated list of registered users. Use limit to control the number of results and offset to skip users.",
            )
async def get_users(limit: int = Query(100, ge = 1, le = 100), 
                    offset: int = Query(0, ge = 0), 
                    db: Session = Depends(get_db)):
    return  get_users_service(limit, offset, db)
    
@router.get("/users/{user_id}",
            response_model = UserReturn,
            summary="Get a user by ID",
            description="Returns a specific user by their ID.",
            responses= {
                404: {
                "description": "User not found",
                "model": ErrorReturn}
            })
async def get_user_id(user_id: int,
                    db: Session = Depends(get_db)):
    return get_user_by_id(user_id, db)

@router.get("/users/{user_id}/bookings",
            response_model = list[BookingReturn],
            summary="Get user's bookings",
            description="Returns a paginated list of bookings belonging to the specified user.",
            responses= {
                404: {
                "description": "User not found",
                "model": ErrorReturn}
            })
async def get_users_bookings(user_id: int, 
                            limit:int = Query(100, ge=1, le= 100),
                            offset: int = Query(0, ge=0),
                            db: Session = Depends(get_db)):
    return get_users_booking_service(user_id, limit, offset, db)

@router.post("/users",
            response_model = UserReturn,
            summary="Create a new user",
            description="Creates a new user account. The email address must be unique.",
            responses={
                400: {
                "description": "This email already exists",
                "model": ErrorReturn}
            })
async def post_user(user: UserCreate,
                    db: Session = Depends(get_db)):
    return  create_user(user, db)

@router.put("/users/{user_id}",
            response_model = UserReturn,
            summary="Update a user",
            description="Replaces the user's editable information.",
            responses={
                400: {
                "description": "This email already exists",
                "model": ErrorReturn},
                404: {
                "description": "User not found",
                "model": ErrorReturn}
            })
async def put_user(user_id: int,
                   user: UserChange,
                   db: Session = Depends(get_db)):
    return update_user(user_id, user, db)

@router.patch("/users/{user_id}",
            response_model = UserReturn,
            summary="Partially update a user",
            description="Updates only the fields provided in the request.",
            responses={
                400: {
                "description": "This email already exists",
                "model": ErrorReturn},
                404: {
                "description": "User not found",
                "model": ErrorReturn}
            })
async def patch_user(user_id: int,
                     user: UserChange,
                     db: Session = Depends(get_db)):
    return patch_user_service(user_id, user, db)

@router.delete("/users/{user_id}",
            summary="Delete a user",
            description="Deletes a user by their ID.",
            responses={
                404: {
                "description": "User not found",
                "model": ErrorReturn}
            })
async def delete_user(user_id: int,
                      db: Session = Depends(get_db)):      
    return delete_user_service(user_id, db)