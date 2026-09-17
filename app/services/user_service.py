from sqlalchemy.orm import Session
from app.db_models.user import User
from app.models.user import UserCreate, UserChange
from app.services.password_service import hash_password
from app.exceptions.booking import UserNotFoundError


def create_user(user, db: Session):
    new_user = User(
        name = user.name,
        email = user.email,
        password_hash = hash_password(user.password)
        )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_users_service(limit: int, offset: int, db: Session):
    return db.query(User).order_by(User.id.asc()).limit(limit).offset(offset).all()

def get_user_by_id(user_id: int, db: Session):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise UserNotFoundError()
    return user

def update_user(user_id: int, user, db: Session):
    change_user = get_user_by_id(user_id, db)
    change_user.name = user.name
    db.commit()
    db.refresh(change_user)
    return change_user

def patch_user_service(user_id: int, user, db: Session):
    change_user = get_user_by_id(user_id, db)
    user = user.model_dump(exclude_unset = True)
    for key, value in user.items():
        setattr(change_user, key, value)
    db.commit()   
    db.refresh(change_user) 
    return change_user