from sqlalchemy import Integer,String,Column,ForeignKey,Boolean,DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime
class Users(Base):
    __tablename__ = "users"
    id = Column(Integer,primary_key=True)
    email = Column(String)
    hashed_password = Column(String)
    books = relationship("Books",back_populates="user")
class Books(Base):
    __tablename__ = "books"
    id = Column(Integer,primary_key=True)
    genre = Column(String)
    author = Column(String)
    title = Column(String)
    published_year = Column(Integer)
    available = Column(Boolean)
    created_at = Column(DateTime,default=datetime.utcnow())
    owner_id = Column(Integer,ForeignKey("users.id"))
    user = relationship("Users",back_populates="books")