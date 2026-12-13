from sqlalchemy import String,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column

from app.database.database import Base
class Category(Base):
    __tablename__ = "categories" #--> tels actual name of the databse table

    id:Mapped[int]=mapped_column(
        primary_key=True,
        index=True
    )

    user_id:Mapped[int]=mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )
    name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    type: Mapped[str] = mapped_column(
        String(10),
        nullable=False
    )