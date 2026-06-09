from fastapi import Depends,HTTPException,APIRouter
from models import Books
from schemas import Book,Book_Response,Book_Update
from database import get_db
from sqlalchemy.orm import Session
from datetime import datetime
from auth import get_current_user
router = APIRouter(prefix="/books",tags=["/Books"])
@router.post("/",status_code=201)
def create_book(book:Book,db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    book_data = Books(
        genre = book.genre,
        author = book.author,
        title = book.title,
        created_at = datetime.utcnow(),
        published_year = book.published_year,
        available = book.available,
        owner_id = current_user.id
    )
    db.add(book_data)
    db.commit()
    db.refresh(book_data)
    return book_data
@router.get("/page")
def get_books(limit:int=10,skip:int=0,db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    books = (db.query(Books).filter(Books.owner_id == current_user.id).offset(skip).limit(limit)).all()
    return books
@router.get("/",response_model=list[Book_Response])
def all_books(genre:str | None =None,available:bool | None=None,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    books = db.query(Books).filter(Books.owner_id == current_user.id)
    if genre:
        books = books.filter(Books.genre == genre)
    if available is not None:
        books = books.filter(Books.available == available)
    return books.all()
@router.get("/{book_id}",response_model=Book_Response)
def get_book(book_id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    book = db.query(Books).filter(Books.id == book_id,Books.owner_id == current_user.id).first()
    if not book:
        raise HTTPException(status_code=404,detail="book not found")
    return book
@router.put("/{book_id}",response_model = Book_Response)
def update_book(book_id:int,update:Book_Update,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    book = db.query(Books).filter(Books.id == book_id,Books.owner_id == current_user.id).first()
    if not book:
        raise HTTPException(status_code=404,detail="book not found")
    if update.genre is not None:
        book.genre = update.genre
    if update.title is not None:
        book.title = update.title
    db.commit()
    db.refresh(book)
    return book
@router.delete("/{book_id}")
def delete_book(book_id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    book = db.query(Books).filter(Books.id == book_id,Books.owner_id == current_user.id).first()
    if not book:
        raise HTTPException(status_code=404,detail="book not found")
    db.delete(book)
    db.commit()
    return {"success":"book deleted"}
