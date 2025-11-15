from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.contact import Contact
from src.schemas.contact import ContactCreate, ContactUpdate

class ContactLogic:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def add_contact(self, payload: ContactCreate):
        existing = await self.db.execute(select(Contact).where(Contact.phone_number == payload.phone_number))
        if existing.scalars().first():
            raise ValueError("Contact with this phone number already exists")

        contact = Contact(
            first_name=payload.first_name,
            last_name=payload.last_name,
            phone_number=payload.phone_number,
            email=payload.email,
            address=payload.address
        )
        self.db.add(contact)
        await self.db.commit()
        await self.db.refresh(contact)
        return contact

    async def get_all_contacts(self, search: str = None):
        q = select(Contact)
        if search:
            like_pattern = f"%{search}%"
            q = q.where(
                (Contact.first_name.ilike(like_pattern)) |
                (Contact.last_name.ilike(like_pattern)) |
                (Contact.phone_number.ilike(like_pattern)) |
                (Contact.email.ilike(like_pattern))
            )
        result = await self.db.execute(q)
        return result.scalars().all()

    async def get_by_uuid(self, contact_uuid: str):
        return await self.db.get(Contact, contact_uuid)

    async def update_contact(self, contact_uuid: str, payload: ContactUpdate):
        contact = await self.db.get(Contact, contact_uuid)
        if not contact:
            return None
        for key, value in payload.model_dump(exclude_unset=True).items():
            setattr(contact, key, value)
        await self.db.commit()
        await self.db.refresh(contact)
        return contact

    async def delete_contact(self, contact_uuid: str):
        contact = await self.db.get(Contact, contact_uuid)
        if not contact:
            return False
        await self.db.delete(contact)
        await self.db.commit()
        return True

    async def get_stats(self):
        result = await self.db.execute(select(Contact))
        contacts = result.scalars().all()
        total = len(contacts)
        with_email = sum(1 for c in contacts if c.email)
        with_address = sum(1 for c in contacts if c.address)
        return {"total": total, "with_email": with_email, "with_address": with_address}