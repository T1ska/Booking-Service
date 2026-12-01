from pydantic import BaseModel, ConfigDict, Field, AfterValidator, model_validator
from typing import Annotated

class ResourceCreate(BaseModel):
    name: Annotated[str, AfterValidator(lambda x: x.strip()), Field(min_length=3, max_length=20)]
    type: Annotated[str, AfterValidator(lambda x: x.strip()), Field(min_length=3, max_length=20)]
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
    name: Annotated[str | None, AfterValidator(lambda x: x.strip() if x is not None else None), Field(default=None, min_length=3, max_length=20)]
    type: Annotated[str | None, AfterValidator(lambda x: x.strip() if x is not None else None), Field(default=None, min_length=3, max_length=20)]
    description: str | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def check_None(self):
        if self.name is None and self.type is None and self.description is None and self.is_active is None:
            raise ValueError("At least one field must be provided")
        return self

class ResourceUpdate(BaseModel):
    name: Annotated[str, AfterValidator(lambda x: x.strip()), Field(min_length=3, max_length=20)]
    type: Annotated[str, AfterValidator(lambda x: x.strip()), Field(min_length=3, max_length=20)]
    description: str | None = None
    is_active: bool
    