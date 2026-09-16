from app.database import engine
from app.db_models.base import Base
from app.db_models.resource import Resource
from app.db_models.user import User
from app.db_models.booking import Booking

Base.metadata.create_all(engine)

print("Tables created!")