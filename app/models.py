from pydantic import BaseModel, Field

class User(BaseModel):
    # Data model for a user with simple validation
    id: int
    name: str = Field(..., max_length=50, min_length=5)
    email: str = Field(..., pattern=r'^[\w\.-]+@[\w\.-]+\.\w{2,4}$')
