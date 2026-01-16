from fastapi import APIRouter, Depends, status, HTTPException
from blog import database, schemas, models
from sqlalchemy.orm import Session
from blog.hashing import Hash
from typing import List
from blog.repository import user

router: APIRouter = APIRouter(
    prefix="/user",
    tags=["Users"]
)

get_db = database.get_db

@router.post('/', response_model=schemas.UserResponse)
def create_user(request:schemas.User, db:Session = Depends(get_db)) -> dict:
    return user.create(request, db)
    

@router.get('/',response_model=List[schemas.User])
def get_users(db:Session = Depends(get_db)) -> List[schemas.User]:
    return user.get(db)

@router.get('/{id}', response_model=schemas.UserResponse)
def get_user(id: int, db:Session = Depends(get_db)) -> dict | str:
    return user.get_single(id, db)
    
@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id: int, db:Session = Depends(get_db)):
    return user.delete(id, db)

@router.put('/{id}',status_code=status.HTTP_202_ACCEPTED)
def update_user(id:int, request:schemas.User, db:Session = Depends(get_db)) -> str | dict:
    return user.update(id, request, db)