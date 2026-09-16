from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from app.db_models.base import Base
from datetime import datetime

class Booking(Base):
    __tablename__ = "bookings"
    id: Mapped[int] = mapped_column(primary_key = True)       
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))      
    resource_id: Mapped[int] = mapped_column(ForeignKey("resources.id")) 
    start_time: Mapped[datetime]  = mapped_column()
    end_time: Mapped[datetime]  = mapped_column()   