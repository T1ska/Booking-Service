from app.services.auth_service import login_user, get_current_user, create_access_token
from app.exceptions.app import InvalidCredentialsError, InvalidAuthTokenError
from app.services.auth_service import SECRET_KEY

import pytest
import jwt
import time

def test_login_user_returns_token_for_valid_credentials(user, get_test_db):
    user_data = user("Test Name", "test@example.ru", "12345")
    token = login_user(user_data['email'], '12345', get_test_db)
    assert token is not None

def test_login_user_raises_error_for_wrong_password(user, get_test_db):
    user_data = user("Test Name", "test@example.ru", "12345")
    with pytest.raises(InvalidCredentialsError):
        login_user(user_data['email'], '12354', get_test_db)

def test_login_user_raises_error_for_unknown_email(get_test_db):
    with pytest.raises(InvalidCredentialsError):
        login_user("wrong", '12345', get_test_db)

def test_login_user_returns_valid_jwt(user, get_test_db):
    user_data = user("Test Name", "test@example.ru", "12345")
    token = login_user(user_data['email'], '12345', get_test_db)
    check_token = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    assert check_token["sub"] == str(user_data['id'])
    assert check_token["exp"] is not None

def test_get_current_user_returns_user_for_valid_token(user, get_test_db):
    user_data = user("Test Name", "test@example.ru", "12345")
    token = login_user(user_data['email'], '12345', get_test_db)
    data_get = get_current_user(token, get_test_db)
    assert data_get.id== user_data['id']

def test_get_current_user_raises_invalid_token_for_invalid_token(get_test_db):
    with pytest.raises(InvalidAuthTokenError):
        get_current_user("wrong", get_test_db)

def test_create_access_token_contains_user_id():
    check_token = jwt.decode(create_access_token("123"), SECRET_KEY, algorithms=["HS256"])
    assert check_token["sub"] == "123"

def test_create_access_token_contains_exp():
    check_token = jwt.decode(create_access_token("123"), SECRET_KEY, algorithms=["HS256"])
    assert check_token["exp"] > time.time()