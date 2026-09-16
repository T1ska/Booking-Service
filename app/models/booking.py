from pydantic import BaseModel, ConfigDict
from datetime import datetime

class BookingCreate(BaseModel):
    user_id: int
    resource_id: int
    start_time: datetime
    end_time: datetime

class BookingReturn(BaseModel):
    id: int
    user_id: int
    resource_id: int
    start_time: datetime
    end_time: datetime
    model_config = ConfigDict(from_attributes=True)

class BookingUpdate(BaseModel):
    user_id: int
    resource_id: int
    start_time: datetime
    end_time: datetime

class BookingPatch(BaseModel):
    user_id: int | None = None
    resource_id: int | None = None
    start_time: datetime | None = None
    end_time: datetime | None = None
    
