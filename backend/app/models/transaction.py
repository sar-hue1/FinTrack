from sqlalchemy import String, ForeignKey, Numeric, Date, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from datetime import date, datetime
from decimal import Decimal

from app.database.database import Base
class Transaction(Base):
    __tablename__ = "transactions"
    id: Mapped[int]=mapped_column(    #--------> Unique transaction ID
        primary_key=True,
        index=True
    )
    user_id:Mapped[int]=mapped_column(  #--------->Identifies the owner
        ForeignKey("users.id"),
        nullable=False
    )
    amount:Mapped[Decimal]=mapped_column(  #--------->Transaction amount
        Numeric(12,2),
        nullable=False
    )
    type: Mapped[str] = mapped_column(  #-------->Income or expense
        String(10),
        nullable=False
    )

    description: Mapped[str] = mapped_column(   #------->Transaction details
        String(255),
        nullable=False
    )

    transaction_date: Mapped[date] = mapped_column(  #------->Date of transaction
        Date,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column( #-------->When the record was created
        DateTime(timezone=True),
        server_default=func.now()
    )
