from pydantic import BaseModel,EmailStr


class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr | None=None


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr | None=None

    class Config:
        from_attributes = True

class EmployeeUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None