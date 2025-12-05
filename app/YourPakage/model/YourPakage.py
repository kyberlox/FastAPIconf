from sqlalchemy import Column, Integer, String, Float, DateTime, func
from .database import Base, async_sessionmaker

class YourPakage(Base):
    __tablename__ = "YourPakage"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    value = Column(Float, nullable=False)
    date = Column(DateTime(timezone=True), server_default=func.now())