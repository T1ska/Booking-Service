from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from app.db_models.user import User
from app.services.user_service import get_user_by_email
from app.services.password_service import verify_password
from app.exceptions.app import InvalidCredentialsError, InvalidAuthTokenError, UserNotFoundError
from sqlalchemy.orm import Session
from jwt.exceptions import InvalidTokenError
from app.services.user_service import get_user_by_id

import os
import jwt


load_dotenv()
SECRET_KEY = os.getenv("JWT_SECRET")
if SECRET_KEY is None:
    raise ValueError("JWT_SECRET is not set")

def create_access_token(user_id):
    expiration_time = datetime.now(timezone.utc) + timedelta(minutes=15)
    token = jwt.encode(
    {"sub": str(user_id), "exp": expiration_time},
    SECRET_KEY,
    algorithm="HS256"
    )
    return token

def login_user(email, password, db: Session):
    user = get_user_by_email(email, db)
    if user is None:
        raise InvalidCredentialsError()
    if verify_password(password, user.password_hash):
        return create_access_token(user.id)
    else:
        raise InvalidCredentialsError()

def get_current_user(token, db: Session):
    try:
        decode_token = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        user = get_user_by_id(int(decode_token["sub"]), db)
    except InvalidTokenError:
        raise InvalidAuthTokenError()
    except UserNotFoundError:
        raise InvalidAuthTokenError()
    return user