from pydantic import BaseModel, ConfigDict

class ResourceCreate(BaseModel):
    name: str
    type: str
    description: str | None = None
    is_active: bool = True

class ResourceReturn(BaseModel):
    id: int
    name: str
    type: str
    description: str | None = None
    is_active: bool
    model_config = ConfigDict(from_attributes=True)

class ResourcePatch(BaseModel):
    name: str | None = None
    type: str | None = None
    description: str | None = None
    is_active: bool | None = None

class ResourceUpdate(BaseModel):
    name: str
    type: str
    description: str | None = None
    is_active: bool
    