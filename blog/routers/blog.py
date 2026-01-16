from fastapi import APIRouter, Depends, status, HTTPException
from blog import schemas, models, database, oauth2
from typing import List
from sqlalchemy.orm import Session
from blog.repository import blog

router:APIRouter = APIRouter(
    prefix="/blog",
    tags=['Blogs']
)

get_db = database.get_db

@router.get('/',response_model=List[schemas.BlogResponse])
def all(db: Session = Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user))-> List[schemas.BlogResponse]:
   return blog.get_all(db)

@router.post('/',status_code=status.HTTP_201_CREATED, response_model=schemas.BlogResponse)
def create(request: schemas.Blog, db: Session = Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user)) -> schemas.BlogResponse:
    return blog.create(request, db)

@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def destroy(id:int, db:Session = Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.delete(id, db)

@router.put('/{id}',status_code=status.HTTP_202_ACCEPTED, response_model=schemas.BlogResponse)
def update(id:int, request:schemas.Blog, db:Session = Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user)) -> str | dict:
    return blog.update(id, request, db)

@router.get('/{id}',status_code=status.HTTP_200_OK, response_model=schemas.BlogResponse)
def show(id:int, db:Session = Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user)) -> schemas.BlogResponse | dict:
    return blog.get_single(id, db)
