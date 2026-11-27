import secrets

import art
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from . import models, schemas


def get_aurhor(db: Session, author_id: int):
    return db.query(models.Author).filter(models.Author.id == author_id).first()


def get_author(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Author).offset(skip).limit(limit).all()


def get_books(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Book).offset(skip).limit(limit).all()


def create_author(db: Session, author: schemas.AuthorCreate):
    db_author = models.Author(
        name=author.name)
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author


def create_autograf_book(db: Session, book: schemas.BookCreate, author_id: int):
    db_book = models.Book(**book.dict(), author_id=author_id)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_user(db: Session, login: art):
    return db.query(models.User).filter(models.User.login == login).first()

def create_user(db: Session, user: schemas.UserCreate, right: str = 'user'):
    salf = secrets.token_hex(16)

    hashed_password = pwd_context.hash(user.password + salf)

    db_user = models.User(login=user.login, hashed_password=hashed_password,
                          salf=salf, right=right)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user