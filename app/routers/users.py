from fastapi import APIRouter, Depends, HTTPException, Query
from app.database import get_db
from sqlalchemy.orm import Session
from app.db_models.user import User
from app.models.user import UserCreate, UserChange, UserReturn
from app.models.booking import BookingReturn
from app.db_models.booking import Booking


router = APIRouter()


@router.get("/users", response_model = list[UserReturn])
async def get_users(limit: int = Query(100, ge = 1, le = 100), offset: int = Query(0, ge = 0), db: Session = Depends(get_db)):
    return db.query(User).order_by(User.id.asc()).limit(limit).offset(offset).all()
    
@router.get("/users/{user_id}", response_model = UserReturn )
async def get_user_id(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.get("/users/{user_id}/bookings", response_model = list[BookingReturn])
async def get_users_bookings(user_id: int, limit:int = Query(100, ge=1, le= 100), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    user =  db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db.query(Booking).filter(Booking.user_id == user_id).order_by(Booking.start_time.asc()).limit(limit).offset(offset).all()

@router.post("/users", response_model = UserReturn)
async def post_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(name = user.name)
    db.add(new_user)
    db.commit()
    return new_user

@router.put("/users/{user_id}", response_model = UserReturn)
async def put_user(user_id: int, user: UserChange, db: Session = Depends(get_db)):
    change_user = db.query(User).filter(User.id == user_id).first()
    if change_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    change_user.name = user.name
    db.commit()
    return change_user

@router.patch("/users/{user_id}", response_model = UserReturn)
async def patch_user(user_id: int, user: UserChange, db: Session = Depends(get_db)):
    change_user = db.query(User).filter(User.id == user_id).first()
    if change_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    user = user.model_dump(exclude_unset = True)
    for key, value in user.items():
        setattr(change_user, key, value)
    db.commit()    
    return change_user

@router.delete("/users/{user_id}")
async def delete_user(user_id: int, db: Session = Depends(get_db)):      
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": "User deleted"}