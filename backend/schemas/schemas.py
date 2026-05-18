from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UserCreate(BaseModel):
    full_name: str
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str


class UserOut(BaseModel):
    id: int
    full_name: str
    email: str
    role: str

    class Config:
        from_attributes = True


class UserMini(BaseModel):
    id: int
    full_name: str
    email: str

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserOut


class CarBase(BaseModel):
    brand: str
    model: str
    year: int
    price: float
    mileage: int
    fuel: str
    gearbox: str
    body_type: str
    city: str
    vin: Optional[str] = None
    status: Optional[str] = "active"
    description: Optional[str] = None
    image_url: Optional[str] = None


class CarCreate(CarBase):
    pass


class CarUpdate(BaseModel):
    brand: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    price: Optional[float] = None
    mileage: Optional[int] = None
    fuel: Optional[str] = None
    gearbox: Optional[str] = None
    body_type: Optional[str] = None
    city: Optional[str] = None
    vin: Optional[str] = None
    status: Optional[str] = None
    description: Optional[str] = None
    image_url: Optional[str] = None


class CarOut(CarBase):
    id: int
    smart_score: float

    class Config:
        from_attributes = True


class ApplicationCreate(BaseModel):
    car_id: int
    comment: Optional[str] = None


class ApplicationOut(BaseModel):
    id: int
    user_id: int
    car_id: int
    comment: Optional[str] = None
    status: str
    created_at: datetime
    user: Optional[UserMini] = None

    class Config:
        from_attributes = True


class MessageCreate(BaseModel):
    car_id: int
    text: str


class MessageOut(BaseModel):
    id: int
    user_id: int
    car_id: int
    text: str
    created_at: datetime

    class Config:
        from_attributes = True
