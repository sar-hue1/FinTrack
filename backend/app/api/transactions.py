
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database.database import get_db
from app.models.transaction import Transaction
from app.models.user import User
from app.models.category import Category
from app.schemas.transaction import (
    TransactionCreate,
    TransactionResponse,
    TransactionUpdate
)

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


# CREATE TRANSACTION
@router.post("/", response_model=TransactionResponse)
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == transaction.user_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    category = db.query(Category).filter(
        Category.id == transaction.category_id,
        Category.user_id == transaction.user_id
    ).first()

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found for this user"
        )

    if category.type != transaction.type:
        raise HTTPException(
            status_code=400,
            detail="Category type must match transaction type"
        )

    new_transaction = Transaction(
        user_id=transaction.user_id,
        category_id=transaction.category_id,
        amount=transaction.amount,
        type=transaction.type,
        description=transaction.description,
        transaction_date=transaction.transaction_date

    )

    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)

    return new_transaction


# GET ALL TRANSACTIONS
@router.get("/", response_model=list[TransactionResponse])
def get_transactions(
    db: Session = Depends(get_db)
):

    transactions = db.query(Transaction).all()

    return transactions


# GET TRANSACTIONS BY USER
@router.get("/user/{user_id}", response_model=list[TransactionResponse])
def get_user_transactions(
    user_id: int,
    db: Session = Depends(get_db)
):

    transactions = db.query(Transaction).filter(
        Transaction.user_id == user_id
    ).all()

    return transactions


# FILTER BY TYPE
@router.get("/type/{transaction_type}", response_model=list[TransactionResponse])
def filter_transactions(
    transaction_type: str,
    db: Session = Depends(get_db)
):

    if transaction_type not in ["income", "expense"]:
        raise HTTPException(
            status_code=400,
            detail="Type must be income or expense"
        )

    transactions = db.query(Transaction).filter(
        Transaction.type == transaction_type
    ).all()

    return transactions

@router.get("/summary/{user_id}")
def get_transaction_summary(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    income = db.query(
        func.coalesce(func.sum(Transaction.amount), 0)
    ).filter(
        Transaction.user_id == user_id,
        Transaction.type == "income"
    ).scalar()

    expenses = db.query(
        func.coalesce(func.sum(Transaction.amount), 0)
    ).filter(
        Transaction.user_id == user_id,
        Transaction.type == "expense"
    ).scalar()

    return {
        "user_id": user_id,
        "total_income": income,
        "total_expenses": expenses,
        "balance": income - expenses
    }
@router.get("/{transaction_id}", response_model=TransactionResponse)
def get_transaction(transaction_id: int, db: Session = Depends(get_db)):

    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id
    ).first()

    if transaction is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )
    changes = updated_data.model_dump(exclude_unset=True)
    if "category_id" in changes and changes["category_id"] is None:
        raise HTTPException(
            status_code=400,
            detail="Category cannot be empty"
        )

    new_category_id = changes.get(
        "category_id",
        transaction.category_id
    )

    new_type = changes.get(
        "type",
        transaction.type
    )

    category = db.query(Category).filter(
        Category.id == new_category_id,
        Category.user_id == transaction.user_id
    ).first()

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found for this user"
        )

    if category.type != new_type:
        raise HTTPException(
            status_code=400,
            detail="Category type must match transaction type"
        )

    for key, value in changes.items():
        setattr(transaction, key, value)

    db.commit()
    db.refresh(transaction)

    return transaction

@router.delete("/{transaction_id}")
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id
    ).first()

    if transaction is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    db.delete(transaction)
    db.commit()

    return {"message": "Transaction deleted successfully"}
