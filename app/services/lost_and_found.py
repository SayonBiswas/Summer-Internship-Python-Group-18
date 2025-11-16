from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models import Announcement, User, LostFoundItem
from app.schema import LostAndFound, announcementCreate, announcementOut, lostandfound
from app.core.db import get_db
from app.core.security import require_admin
from typing import List

router = APIRouter()

# ----------------------------
# GET /announcements
# ----------------------------
@router.get("/lostfound", response_model=List[LostAndFound])
def list_lostfound(db: Session = Depends(get_db)):
    lost_found = db.query(LostFoundItem).order_by(LostFoundItem.created_at.desc()).all()

    print(lost_found)
    return lost_found

@router.get("/admin/lostfound/{id}/get")
def get_specific(
    id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    lost_found = db.query(LostFoundItem).filter(LostFoundItem.id == id).first()
    if not lost_found:
        raise HTTPException(status_code=404, detail="lostfound not found")
    
    return (lost_found)


# ----------------------------
# POST /admin/lost-and-found
# ----------------------------
@router.post("/admin/lost-found", status_code=201)
def create_lost_and_found(
    payload: lostandfound,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    lost_found = LostFoundItem(
        title=payload.title,
        description=payload.description,
        is_found = payload.is_found,
        created_by=current_user.id
    )
    db.add(lost_found)
    db.commit()
    db.refresh(lost_found)
    return {"message": "Lost and found created", "id": lost_found.id}


# ----------------------------
# DELETE /admin/lost_and_found/{id}/delete
# ----------------------------
@router.delete("/admin/lostfound/{id}/delete")
def delete_lost_and_found(
    id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    lost_found = db.query(LostFoundItem).filter(LostFoundItem.id == id).first()
    if not lost_found:
        raise HTTPException(status_code=404, detail="lostfound not found")

    db.delete(lost_found)
    db.commit()
    return {"message": "lostfound deleted"}
