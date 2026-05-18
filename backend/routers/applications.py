from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.models import Application, Car, User
from schemas.schemas import ApplicationCreate, ApplicationOut
from auth.auth import get_current_user, require_manager

router = APIRouter(prefix="/applications", tags=["applications"])

@router.post("/", response_model=ApplicationOut)
def create_application(data: ApplicationCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    car = db.query(Car).filter(Car.id == data.car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Автомобіль не знайдено")
    app = Application(user_id=user.id, car_id=data.car_id, comment=data.comment)
    db.add(app)
    db.commit()
    db.refresh(app)
    return app

@router.get("/", response_model=list[ApplicationOut])
def get_applications(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if user.role == "manager":
        return db.query(Application).order_by(Application.id.desc()).all()
    return db.query(Application).filter(Application.user_id == user.id).order_by(Application.id.desc()).all()

@router.patch("/{app_id}/status")
def update_application_status(app_id: int, status: str, db: Session = Depends(get_db), manager: User = Depends(require_manager)):
    app = db.query(Application).filter(Application.id == app_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="Заявку не знайдено")
    app.status = status
    db.commit()
    return {"message": "Статус заявки оновлено"}


@router.delete("/{application_id}")
def delete_application(
    application_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    application = db.query(Application).filter(Application.id == application_id).first()

    if not application:
        raise HTTPException(status_code=404, detail="Заявку не знайдено")

    if user.role != "manager" and application.user_id != user.id:
        raise HTTPException(status_code=403, detail="Немає прав на видалення цієї заявки")

    db.delete(application)
    db.commit()

    return {"message": "Заявку видалено"}