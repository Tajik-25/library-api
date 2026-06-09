from pydantic import BaseModel,ConfigDict
from typing import Optional
from datetime import datetime
class User(BaseModel):
    email :str
    password:str
class Book(BaseModel):
    genre:str
    author:str
    title:str
    published_year:int
    available:bool
class Book_Response(BaseModel):
    id:int
    genre:str
    title:str
    author:str
    published_year:int
    available:bool
    created_at:datetime
    owner_id:int
    model_config=ConfigDict(from_attributes=True)
class Book_Update(BaseModel):
    genre:Optional[str]=None
    title:Optional[str]=None