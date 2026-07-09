from pydantic import BaseModel, ConfigDict, field_validator
from typing import Optional

ALLOWED_ROOM_SIZE = {"SMALL", "MEDIUM", "LARGE"}
ALLOWED_STATUS = {"VACANT", "OCCUPIED"}


class BoardingSlotCreate(BaseModel):
    slot_number: str
    room_size: str
    price_per_day: float
    status: str = "VACANT"

    @field_validator("slot_number")
    @classmethod
    def validate_slot_number(cls, v):
        if not v or not v.strip():
            raise ValueError("slot_number không được để rỗng")
        return v

    @field_validator("room_size")
    @classmethod
    def validate_room_size(cls, v):
        if v not in ALLOWED_ROOM_SIZE:
            raise ValueError(f"room_size phải là một trong các giá trị: {', '.join(ALLOWED_ROOM_SIZE)}")
        return v

    @field_validator("price_per_day")
    @classmethod
    def validate_price_per_day(cls, v):
        if v <= 0:
            raise ValueError("price_per_day phải là số lớn hơn 0")
        return v

    @field_validator("status")
    @classmethod
    def validate_status(cls, v):
        if v not in ALLOWED_STATUS:
            raise ValueError(f"status phải là một trong các giá trị: {', '.join(ALLOWED_STATUS)}")
        return v


class BoardingSlotUpdate(BaseModel):
    slot_number: Optional[str] = None
    room_size: Optional[str] = None
    price_per_day: Optional[float] = None
    status: Optional[str] = None

    @field_validator("slot_number")
    @classmethod
    def validate_slot_number(cls, v):
        if v is not None and not v.strip():
            raise ValueError("slot_number không được để rỗng")
        return v

    @field_validator("room_size")
    @classmethod
    def validate_room_size(cls, v):
        if v is not None and v not in ALLOWED_ROOM_SIZE:
            raise ValueError(f"room_size phải là một trong các giá trị: {', '.join(ALLOWED_ROOM_SIZE)}")
        return v

    @field_validator("price_per_day")
    @classmethod
    def validate_price_per_day(cls, v):
        if v is not None and v <= 0:
            raise ValueError("price_per_day phải là số lớn hơn 0")
        return v

    @field_validator("status")
    @classmethod
    def validate_status(cls, v):
        if v is not None and v not in ALLOWED_STATUS:
            raise ValueError(f"status phải là một trong các giá trị: {', '.join(ALLOWED_STATUS)}")
        return v


class BoardingSlotResponse(BaseModel):
    id: int
    slot_number: str
    room_size: str
    price_per_day: float
    status: str

    model_config = ConfigDict(from_attributes=True)