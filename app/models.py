from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, DateTime
from datetime import datetime
class Base(DeclarativeBase):
    pass


class TimeEntriesDB(Base):
    __tablename__ = "time_entries"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    startTime: Mapped[datetime] = mapped_column(nullable=False)
    endTime: Mapped[datetime] = mapped_column(nullable=True)
    duration: Mapped[int] = mapped_column(Integer, nullable=True)


