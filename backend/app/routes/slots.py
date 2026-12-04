from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database import get_db
from app.schemas import SlotsResponse
from app.services.booking import list_slots_for_date

router = APIRouter(prefix="/slots", tags=["slots"])


@router.get("", response_model=SlotsResponse)
def get_slots(
    date_param: date = Query(..., alias="date", description="Date in YYYY-MM-DD format"),
    tz: str = Query(default="UTC", description="Guest IANA timezone, e.g. Asia/Kolkata"),
    db: Session = Depends(get_db),
) -> SlotsResponse:
    """Return available booking slots for a date in the guest's timezone."""
    settings = get_settings()
    slots = list_slots_for_date(db=db, target_date=date_param, guest_timezone=tz)
    return SlotsResponse(
        date=date_param,
        timezone=tz,
        slot_minutes=settings.slot_minutes,
        slots=slots,
    )
