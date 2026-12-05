from fastapi import APIRouter, HTTPException
from app.models.License import License
from app.models.Entitlement import Entitlement
from sqlmodel import Session, select, SQLModel
import random
from app.repository.repository import SessionDep


router = APIRouter()

@router.post("/license")
def create_license(license: License, session: SessionDep):
    id = license.entitlementId
    entitlement = session.get(Entitlement, id)
    if not entitlement:
        raise HTTPException(status_code=404, detail="Entitlement not found")
    entitlement.orderNumber = random.randrange(1000, 9999)
    try:
        session.add(license)
        session.add(entitlement)
        session.commit()
        session.refresh(license)
        return license
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=str(e))
