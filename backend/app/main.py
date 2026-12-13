from fastapi import FastAPI
from app.database.database import engine, Base
from app.api.users import router as users_router
Base.metadata.create_all(bind=engine)
from app.models import user,transaction,category
from app.api.transactions import router as transactions_router
from app.api.categories import router as categories_router
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FinTrack API",
    description="Personal Finance Management System",
    version="1.0"
) #creates out application
app.include_router(transactions_router)
app.include_router(users_router) #-----> tells FastAPI to include all the endpoints defined in users.py.
app.include_router(categories_router)c
@app.get("/") #------> defines api endpoint
def home(): #-------->executes when someone sends a GET request to /
    return { #-------> response back to the client
        'message':'Hey sunshine welcome to FinTrack',
        'status':'Backend is running'
    }