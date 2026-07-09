from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from fastapi import HTTPException
from models import BoardingSlot
from schemas import BoardingSlotCreate, BoardingSlotUpdate


def create_boarding_slot_service(new_slot: BoardingSlotCreate, db: Session):
    new_slot_db = BoardingSlot(
        slot_number=new_slot.slot_number,
        room_size=new_slot.room_size,
        price_per_day=new_slot.price_per_day,
        status=new_slot.status,
    )
    try:
        db.add(new_slot_db)
        db.commit()
        db.refresh(new_slot_db)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Slot number already exists")
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi hệ thống khi thêm khoang lưu trú")
    return new_slot_db


def get_all_boarding_slots_service(db: Session):
    return db.query(BoardingSlot).all()


def get_boarding_slot_service(slot_id: int, db: Session):
    slot_db = db.query(BoardingSlot).filter(BoardingSlot.id == slot_id).first()
    if not slot_db:
        raise HTTPException(status_code=404, detail="Boarding slot not found")
    return slot_db


def update_boarding_slot_service(slot_id: int, update_slot: BoardingSlotUpdate, db: Session):
    slot_db = db.query(BoardingSlot).filter(BoardingSlot.id == slot_id).first()
    if not slot_db:
        raise HTTPException(status_code=404, detail="Boarding slot not found")

    update_data = update_slot.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(slot_db, field, value)

    try:
        db.commit()
        db.refresh(slot_db)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Slot number already exists")
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi hệ thống khi cập nhật khoang lưu trú")
    return slot_db


def delete_boarding_slot_service(slot_id: int, db: Session):
    slot_db = db.query(BoardingSlot).filter(BoardingSlot.id == slot_id).first()
    if not slot_db:
        raise HTTPException(status_code=404, detail="Boarding slot not found")

    try:
        db.delete(slot_db)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi hệ thống khi xóa khoang lưu trú")
    return slot_db