from pydantic import BaseModel,ConfigDict,EmailStr

class UserCreate(BaseModel): #---------> Data required to create a user
    name:str
    email:EmailStr

class UserResponse(BaseModel):  #-------------> Data returned to the client
    id:int
    name:str
    email:EmailStr

class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None

    model_config = ConfigDict(from_attributes=True) #-----------> Fields that can be changed