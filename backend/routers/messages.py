from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.models import Message, Car, User
from schemas.schemas import MessageCreate, MessageOut
from auth.auth import get_current_user

router = APIRouter(prefix="/messages", tags=["messages"])

@router.post("/", response_model=MessageOut)
def create_message(data: MessageCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    car = db.query(Car).filter(Car.id == data.car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Автомобіль не знайдено")
    msg = Message(user_id=user.id, car_id=data.car_id, text=data.text)
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg

@router.get("/my", response_model=list[MessageOut])
def get_my_messages(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return db.query(Message).filter(Message.user_id == user.id).order_by(Message.created_at.desc()).all()

@router.get("/", response_model=list[MessageOut])
def get_all_messages(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    if user.role != "manager":
        raise HTTPException(
            status_code=403,
            detail="Доступ лише для менеджера"
        )

    return db.query(Message)\
        .order_by(Message.created_at.desc())\
        .all()

@router.get("/{car_id}", response_model=list[MessageOut])
def get_messages(car_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Message).filter(Message.car_id == car_id).order_by(Message.created_at.asc()).all()

@router.delete("/{message_id}")
def delete_message(
    message_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    message = db.query(Message).filter(Message.id == message_id).first()

    if not message:
        raise HTTPException(status_code=404, detail="Повідомлення не знайдено")

    if user.role != "manager" and message.user_id != user.id:
        raise HTTPException(status_code=403, detail="Немає прав на видалення цього повідомлення")

    db.delete(message)
    db.commit()

    return {"message": "Повідомлення видалено"}