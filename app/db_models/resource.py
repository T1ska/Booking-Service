from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from app.db_models.base import Base

class Resource(Base):
    __tablename__ = "resources"
    id: Mapped[int] = mapped_column(primary_key = True)
    name: Mapped[str] = mapped_column(String(100))
    type: Mapped[str] = mapped_column(String(100))
    description: Mapped[str|None] = mapped_column(String(300))
    is_active: Mapped[bool] = mapped_column(default = True)