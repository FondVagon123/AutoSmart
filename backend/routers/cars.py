from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.models import Car, User
from schemas.schemas import CarCreate, CarUpdate, CarOut
from auth.auth import require_manager
from services.smart_score import calculate_smart_score

router = APIRouter(prefix="/cars", tags=["cars"])

@router.get("/", response_model=list[CarOut])
def get_cars(
    brand: str = None,
    model: str = None,
    fuel: str = None,
    gearbox: str = None,
    min_price: float = None,
    max_price: float = None,
    min_year: int = None,
    max_year: int = None,
    db: Session = Depends(get_db)
):
    query = db.query(Car)
    if brand:
        query = query.filter(Car.brand.ilike(f"%{brand}%"))
    if model:
        query = query.filter(Car.model.ilike(f"%{model}%"))
    if fuel:
        query = query.filter(Car.fuel == fuel)
    if gearbox:
        query = query.filter(Car.gearbox == gearbox)
    if min_price is not None:
        query = query.filter(Car.price >= min_price)
    if max_price is not None:
        query = query.filter(Car.price <= max_price)
    if min_year is not None:
        query = query.filter(Car.year >= min_year)
    if max_year is not None:
        query = query.filter(Car.year <= max_year)
    return query.order_by(Car.id.desc()).all()

@router.get("/{car_id}", response_model=CarOut)
def get_car(car_id: int, db: Session = Depends(get_db)):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Автомобіль не знайдено")
    return car

@router.post("/", response_model=CarOut)
def create_car(data: CarCreate, db: Session = Depends(get_db), manager: User = Depends(require_manager)):
    score = calculate_smart_score(data.year, data.price, data.mileage, data.fuel, data.status or "active")
    car = Car(**data.model_dump(), smart_score=score)
    db.add(car)
    db.commit()
    db.refresh(car)
    return car

@router.put("/{car_id}", response_model=CarOut)
def update_car(car_id: int, data: CarUpdate, db: Session = Depends(get_db), manager: User = Depends(require_manager)):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Автомобіль не знайдено")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(car, key, value)
    car.smart_score = calculate_smart_score(car.year, car.price, car.mileage, car.fuel, car.status)
    db.commit()
    db.refresh(car)
    return car

@router.delete("/{car_id}")
def delete_car(car_id: int, db: Session = Depends(get_db), manager: User = Depends(require_manager)):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Автомобіль не знайдено")
    db.delete(car)
    db.commit()
    return {"message": "Оголошення видалено"}
