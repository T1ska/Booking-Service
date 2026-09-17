from sqlalchemy import create_engine, text
from fastapi.testclient import TestClient
from sqlalchemy.orm import sessionmaker
from app.database import get_db
from main import app
from app.db_models.base import Base
from app.db_models.resource import Resource
from app.db_models.user import User
from app.db_models.booking import Booking
from dotenv import load_dotenv

import os
import pytest
load_dotenv()
password = os.getenv("DB_PASSWORD")
test_db = os.getenv("TEST_DB_NAME")
DATABASE_URL = f"postgresql+psycopg://postgres:{password}@localhost:5432/{test_db}"

engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)

TestingSessionLocal = sessionmaker(bind=engine)

@pytest.fixture()
def get_test_db():
    db = TestingSessionLocal()
    def override_get_db():
        return db
    app.dependency_overrides[get_db] = override_get_db
    yield db
    app.dependency_overrides.clear()
    db.execute(text("DELETE FROM bookings"))
    db.execute(text("DELETE FROM resources"))
    db.execute(text("DELETE FROM users"))
    db.commit()
    db.close()

@pytest.fixture()
def client(get_test_db):
    client = TestClient(app)
    yield client

@pytest.fixture()
def user(client):
    def user_create(name, email, password):
        response_post_user = client.post("/users", json = {
            "name": name,
            "email": email,
            "password": password
            })
        assert response_post_user.status_code == 200
        return response_post_user.json()
    return user_create

@pytest.fixture()
def resource(client):
    def resource_create(name, resource_type, description, is_active):
        response_post_resource = client.post("/resources", json = {
                "name": name,
                "type": resource_type,
                "description": description,
                "is_active": is_active
            })
        assert response_post_resource.status_code == 200  
        return response_post_resource.json()
    return resource_create

@pytest.fixture()
def booking(client):
    def booking_create(user_id, resource_id, start_time, end_time):
        response_post_booking = client.post("/bookings", json = {
                "user_id": user_id,
                "resource_id": resource_id,
                "start_time": start_time,
                "end_time": end_time
            })
        assert response_post_booking.status_code == 200  
        return response_post_booking.json()
    return booking_create




