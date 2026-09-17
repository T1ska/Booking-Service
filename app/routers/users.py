from fastapi import APIRouter, Depends, HTTPException, Query
from app.database import get_db
from sqlalchemy.orm import Session
from app.db_models.user import User
from app.models.user import UserCreate, UserChange, UserReturn
from app.models.booking import BookingReturn
from app.db_models.booking import Booking
from app.services.user_service import create_user, get_user_by_id, get_users_service, update_user, patch_user_service


router = APIRouter()


@router.get("/users", response_model = list[UserReturn])
async def get_users(limit: int = Query(100, ge = 1, le = 100), offset: int = Query(0, ge = 0), db: Session = Depends(get_db)):
    return  get_users_service(limit, offset, db)
    
@router.get("/users/{user_id}", response_model = UserReturn )
async def get_user_id(user_id: int, db: Session = Depends(get_db)):
    return get_user_by_id(user_id, db)

@router.get("/users/{user_id}/bookings", response_model = list[BookingReturn])
async def get_users_bookings(user_id: int, limit:int = Query(100, ge=1, le= 100), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    get_user_by_id(user_id, db)
    return db.query(Booking).filter(Booking.user_id == user_id).order_by(Booking.start_time.asc()).limit(limit).offset(offset).all()

@router.post("/users", response_model = UserReturn)
async def post_user(user: UserCreate, db: Session = Depends(get_db)):
    return  create_user(user, db)

@router.put("/users/{user_id}", response_model = UserReturn)
async def put_user(user_id: int, user: UserChange, db: Session = Depends(get_db)):
    return update_user(user_id, user, db)

@router.patch("/users/{user_id}", response_model = UserReturn)
async def patch_user(user_id: int, user: UserChange, db: Session = Depends(get_db)):
    return patch_user_service(user_id, user, db)

@router.delete("/users/{user_id}")
async def delete_user(user_id: int, db: Session = Depends(get_db)):      
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": "User deleted"}