from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.database import get_db
from src.logic.contact_logic import ContactLogic

router = APIRouter(prefix="/stats", tags=["Stats"])

@router.get("/", summary="Get contact statistics")
async def get_stats(db: AsyncSession = Depends(get_db)):
    logic = ContactLogic(db)
    return await logic.get_stats()