from datetime import datetime, timezone
from http import HTTPStatus

from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session

from database import Base, engine, get_database
import models
from schemas import BoardingSlotCreate, BoardingSlotUpdate, BoardingSlotResponse
from boarding_slot_service import (
    create_boarding_slot_service,
    get_all_boarding_slots_service,
    get_boarding_slot_service,
    update_boarding_slot_service,
    delete_boarding_slot_service,
)

Base.metadata.create_all(bind=engine)

app = FastAPI()


def build_response(status_code: int, message: str, data, path: str, error: str = None):
    return JSONResponse(
        status_code=status_code,
        content=jsonable_encoder({
            "statusCode": status_code,
            "message": message,
            "error": error,
            "data": data,
            "path": path,
            "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        })
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    try:
        error_phrase = HTTPStatus(exc.status_code).phrase
    except ValueError:
        error_phrase = None
    return build_response(exc.status_code, exc.detail, None, request.url.path, error=error_phrase)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    first_error = exc.errors()[0]
    message = first_error.get("msg", "Dữ liệu không hợp lệ")
    return build_response(422, message, None, request.url.path, error="Unprocessable Entity")


# 1. POST /boarding-slots - Thêm khoang lưu trú mới
@app.post("/boarding-slots")
def create_boarding_slot(new_slot: BoardingSlotCreate, request: Request, db: Session = Depends(get_database)):
    new_slot_db = create_boarding_slot_service(new_slot=new_slot, db=db)
    data = BoardingSlotResponse.model_validate(new_slot_db).model_dump()
    return build_response(200, "Thêm khoang lưu trú thành công", data, request.url.path)


# 2. GET /boarding-slots - Lấy danh sách tất cả khoang lưu trú
@app.get("/boarding-slots")
def get_all_boarding_slots(request: Request, db: Session = Depends(get_database)):
    slots_db = get_all_boarding_slots_service(db=db)
    data = [BoardingSlotResponse.model_validate(slot).model_dump() for slot in slots_db]
    return build_response(200, "Lấy danh sách thành công", data, request.url.path)


# 3. GET /boarding-slots/{slot_id} - Lấy chi tiết thông tin một khoang lưu trú
@app.get("/boarding-slots/{slot_id}")
def get_boarding_slot(slot_id: int, request: Request, db: Session = Depends(get_database)):
    slot_db = get_boarding_slot_service(slot_id=slot_id, db=db)
    data = BoardingSlotResponse.model_validate(slot_db).model_dump()
    return build_response(200, "Lấy thông tin khoang lưu trú thành công", data, request.url.path)


# 4. PUT /boarding-slots/{slot_id} - Cập nhật thông tin khoang lưu trú
@app.put("/boarding-slots/{slot_id}")
def update_boarding_slot(slot_id: int, update_slot: BoardingSlotUpdate, request: Request, db: Session = Depends(get_database)):
    updated_slot_db = update_boarding_slot_service(slot_id=slot_id, update_slot=update_slot, db=db)
    data = BoardingSlotResponse.model_validate(updated_slot_db).model_dump()
    return build_response(200, "Cập nhật khoang lưu trú thành công", data, request.url.path)


# 5. DELETE /boarding-slots/{slot_id} - Xóa khoang lưu trú khỏi hệ thống
@app.delete("/boarding-slots/{slot_id}")
def delete_boarding_slot(slot_id: int, request: Request, db: Session = Depends(get_database)):
    delete_boarding_slot_service(slot_id=slot_id, db=db)
    return build_response(200, "Xóa khoang lưu trú thành công", None, request.url.path)