from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
from models.models import Car, Application, User
from auth.auth import require_manager

router = APIRouter(prefix="/reports", tags=["reports"])

@router.get("/summary")
def summary(db: Session = Depends(get_db), manager: User = Depends(require_manager)):
    total_cars = db.query(Car).count()
    total_apps = db.query(Application).count()
    sold = db.query(Car).filter(Car.status == "sold").count()
    avg_price = db.query(func.avg(Car.price)).scalar() or 0
    popular_brand = db.query(Car.brand, func.count(Car.id)).group_by(Car.brand).order_by(func.count(Car.id).desc()).first()
    return {
        "total_cars": total_cars,
        "total_applications": total_apps,
        "sold_cars": sold,
        "average_price": round(avg_price, 2),
        "popular_brand": popular_brand[0] if popular_brand else "Немає даних"
    }
