
from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal
from datetime import date
from typing import Literal


class TransactionCreate(BaseModel):
    user_id: int
    category_id:int
    amount: Decimal = Field(gt=0)       #-------->- Field(gt=0) ensures the amount is greater than zero.
    type: Literal["income", "expense"]  #--------> Literal["income", "expense"] restricts the transaction type to those two values.
    description: str
    transaction_date: date


class TransactionResponse(BaseModel):
    id: int
    category_id:int
    user_id: int
    amount: Decimal
    type: Literal["income", "expense"]
    description: str
    transaction_date: date

    model_config = ConfigDict(from_attributes=True)

class TransactionUpdate(BaseModel):
    category_id:int | None=None
    amount: Decimal | None = Field(default=None,gt=0)
    type: Literal["income","expense"] | None=None
    description: str |None=None
    transaction_date: date| None=None