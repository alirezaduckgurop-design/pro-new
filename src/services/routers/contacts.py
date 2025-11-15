from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.database import get_db
from src.logic.contact_logic import ContactLogic
from src.schemas.contact import ContactCreate, ContactUpdate, ContactOut

router = APIRouter(prefix="/contacts", tags=["Contacts"])

@router.post("/", response_model=ContactOut)
async def add_contact(payload: ContactCreate, db: AsyncSession = Depends(get_db)):
    logic = ContactLogic(db)
    try:
        return await logic.add_contact(payload)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@router.get("/", response_model=List[ContactOut])
async def list_contacts(search: Optional[str] = Query(None), db: AsyncSession = Depends(get_db)):
    logic = ContactLogic(db)
    return await logic.get_all_contacts(search)

@router.get("/{contact_uuid}", response_model=ContactOut)
async def get_contact(contact_uuid: str, db: AsyncSession = Depends(get_db)):
    logic = ContactLogic(db)
    contact = await logic.get_by_uuid(contact_uuid)
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return contact

@router.put("/{contact_uuid}", response_model=ContactOut)
async def update_contact(contact_uuid: str, payload: ContactUpdate, db: AsyncSession = Depends(get_db)):
    logic = ContactLogic(db)
    updated = await logic.update_contact(contact_uuid, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="Contact not found")
    return updated

@router.delete("/{contact_uuid}")
async def delete_contact(contact_uuid: str, db: AsyncSession = Depends(get_db)):
    logic = ContactLogic(db)
    deleted = await logic.delete_contact(contact_uuid)
    if not deleted:
        raise HTTPException(status_code=404, detail="Contact not found")
    return {"message": "Contact deleted"}
