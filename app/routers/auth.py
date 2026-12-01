from fastapi import APIRouter, Depends
from app.database import get_db
from sqlalchemy.orm import Session
from app.models.user import UserLogin
from app.models.errors import ErrorReturn
from app.services.auth_service import login_user

router = APIRouter()

@router.post("/auth/login",
            summary="Log in a user",
            description="Authenticates a user using their email and password and returns a JWT access token.",
            responses={
                401: {
                "description": "Incorrect credentials",
                "model": ErrorReturn}
            })
async def post_login_user(user_login: UserLogin,
                        db: Session = Depends(get_db)):
    token = login_user(user_login.email, user_login.password, db)
    return token
