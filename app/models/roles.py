from sqlalchemy import String, Integer, Boolean, DateTime, Column
from sqlalchemy.orm import relationship
from datetime import datetime
from app.databases.db import Base


class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, unique=True)
    name = Column(String(90), default=None, nullable=False)
    description = Column(String(255), default=None, nullable=False)
    status = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)


    users = relationship("User", back_populates="role")
    
