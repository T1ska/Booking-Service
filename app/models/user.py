from pydantic import BaseModel, ConfigDict

class UserCreate(BaseModel):
    name: str

class UserChange(BaseModel):
    name: str | None = None

class UserReturn(BaseModel):
    id: int
    name: str
    model_config = ConfigDict(from_attributes=True)