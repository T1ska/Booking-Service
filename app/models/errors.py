from pydantic import BaseModel

class ErrorReturn(BaseModel):
    error: str
    message: str
