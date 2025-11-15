#نویسنده:علیرضا قادری
#پروژه:دفترچه تلفن

import uuid
from sqlalchemy import Column, String, DateTime
from sqlalchemy.sql import func
from src.db.database import Base

class Contact(Base):
    __tablename__ = "contacts"

    contact_uuid = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=True)
    phone_number = Column(String, nullable=False, unique=True)
    email = Column(String, nullable=True)
    address = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=func.now())