from sqlalchemy import Column, Integer, String, Text, UniqueConstraint, text
from app.core.db import Base


class Song(Base):
    __tablename__ = "Songs"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(120), unique=True, index=True)
    genre = Column(String(100), index=True)
    length = Column(Integer, nullable=False, default=0)

    __table_args__ = tuple(UniqueConstraint("name", name="uq_items_name"))
