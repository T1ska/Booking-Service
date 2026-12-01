from app.services.auth_service import SECRET_KEY
import jwt
from datetime import datetime, timedelta, timezone


def test_login_endpoint_returns_token(user, client):
    user_data = user("Test Name", "test@example.ru", "12345")
    response_post_user_auth= client.post("/auth/login", json = {
                "email": user_data['email'],
                "password": '12345'
            })
    user_auth_data = response_post_user_auth.json()
    assert response_post_user_auth.status_code == 200  
    assert user_auth_data is not None

def test_login_endpoint_returns_valid_jwt(user, client):
    user_data = user("Test Name", "test@example.ru", "12345")
    response_post_user_auth= client.post("/auth/login", json = {
                "email": user_data['email'],
                "password": '12345'
            })
    user_auth_data = response_post_user_auth.json()
    check_token = jwt.decode(user_auth_data, SECRET_KEY, algorithms=["HS256"])
    assert check_token["sub"] == str(user_data['id'])
    assert check_token["exp"] is not None

def test_login_endpoint_returns_401_for_unknown_email(client):
    response_user_auth = client.post("/auth/login", json={
        "email": "wrong",
        "password": "12345"
    })
    user_auth_data = response_user_auth.json()
    assert response_user_auth.status_code == 401
    assert user_auth_data["message"] == "Incorrect credentials"
    assert user_auth_data["error"] == "InvalidCredentialsError"


def test_login_endpoint_returns_401_for_wrong_password(client):
    response_user_auth = client.post("/auth/login", json={
        "email": "test@example.ru",
        "password": "wrong"
    })
    user_auth_data = response_user_auth.json()
    assert response_user_auth.status_code == 401
    assert user_auth_data["message"] == "Incorrect credentials"
    assert user_auth_data["error"] == "InvalidCredentialsError"

def test_get_bookings_requires_authentication(client):
    response = client.get("/bookings")
    assert response.status_code == 401

def test_get_bookings_accepts_valid_token(user, client):
    user_data = user("Test Name", "test@example.ru", "12345")
    response_post_auth = client.post("/auth/login", json={
        "email": user_data['email'],
        "password": "12345"
    })
    response_post_auth_data = response_post_auth.json()
    headers = {
    "Authorization": f"Bearer {response_post_auth_data}"
    }
    response_get = client.get("/bookings", headers = headers)
    assert response_get.status_code == 200

def test_get_bookings_rejects_invalid_token(client):
    token = "wrong"
    headers = {
    "Authorization": f"Bearer {token}"
    }
    response_get = client.get("/bookings", headers = headers)
    assert response_get.status_code == 401 

def test_get_bookings_rejects_expired_token(user, client):
    user_data = user("Test Name", "test@example.ru", "12345")
    expiration_time = datetime.now(timezone.utc) - timedelta(minutes=15)
    token = jwt.encode(
    {"sub": str(user_data['id']), "exp": expiration_time},
    SECRET_KEY,
    algorithm="HS256"
    )
    headers = {
        "Authorization": f"Bearer {token}"
        }
    response_get = client.get("/bookings", headers = headers)
    data = response_get.json()
    assert response_get.status_code == 401 
    assert data["message"] == "Invalid token"
    assert data["error"] == "InvalidAuthTokenError"

def test_get_bookings_rejects_token_for_unknown_user(client):
    expiration_time = datetime.now(timezone.utc) + timedelta(minutes=15)
    token = jwt.encode(
        {"sub": str(999999), "exp": expiration_time},
        SECRET_KEY,
        algorithm="HS256"
    )
    headers = {
        "Authorization": f"Bearer {token}"
        }
    response_get = client.get("/bookings", headers = headers)
    data = response_get.json()
    assert response_get.status_code == 401 
    assert data["message"] == "Invalid token"
    assert data["error"] == "InvalidAuthTokenError"

def test_get_bookings_returns_only_current_user_bookings(client, user, resource, booking, auth_headers): 
    user_data_1 = user("User1", "test1@exmaple.ru", '12345')
    user_data_2 = user("User2", "test2@exmaple.ru", '54321')
    resource_data = resource("Meeting Room", "room", "Room for meetings", True)
    booking_data_1 = booking(user_data_1, '12345', resource_data["id"], "2026-09-20T10:00:00+03:00", "2026-09-20T11:00:00+03:00")
    booking_data_2 = booking(user_data_2, '54321', resource_data["id"], "2026-09-20T11:00:00+03:00", "2026-09-20T12:00:00+03:00")

    response_get = client.get("/bookings", headers = auth_headers(user_data_1, '12345'))
    get_data = response_get.json()
    assert response_get.status_code == 200
    assert any(booking.get("id") == booking_data_1['id'] for booking in get_data)
    assert not any(booking.get("id") == booking_data_2['id'] for booking in get_data)
