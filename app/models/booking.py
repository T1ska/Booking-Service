from pydantic import BaseModel, ConfigDict, model_validator, Field
from datetime import datetime


class BookingCreate(BaseModel):
    resource_id: int = Field(ge=1)
    start_time: datetime
    end_time: datetime

    @model_validator(mode="after")
    def check_tz(self):
        if self.start_time.tzinfo is None or self.end_time.tzinfo is None:
            raise ValueError("Datetime must include timezone information")
        return self

class BookingReturn(BaseModel):
    id: int
    user_id: int
    resource_id: int
    start_time: datetime
    end_time: datetime
    model_config = ConfigDict(from_attributes=True)

class BookingUpdate(BaseModel):
    resource_id: int = Field(ge=1)
    start_time: datetime
    end_time: datetime

    @model_validator(mode="after")
    def check_tz(self):
        if self.start_time.tzinfo is None or self.end_time.tzinfo is None:
            raise ValueError("Datetime must include timezone information")
        return self

class BookingPatch(BaseModel):
    resource_id: int | None = Field(None, ge=1)
    start_time: datetime | None = None
    end_time: datetime | None = None

    @model_validator(mode="after")
    def check_tz(self):
        if self.start_time is not None and self.start_time.tzinfo is None:
            raise ValueError("Datetime must include timezone information")
        if self.end_time is not None and self.end_time.tzinfo is None:
            raise ValueError("Datetime must include timezone information")
        return self
    
    @model_validator(mode="after")
    def check_None(self):
        if self.resource_id is None and self.start_time is None and self.end_time is None:
            raise ValueError("At least one field must be provided")
        return self