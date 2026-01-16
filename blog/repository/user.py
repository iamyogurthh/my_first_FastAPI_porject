from sqlalchemy.orm import Session
from blog import models, schemas
from fastapi import status, HTTPException
from blog.hashing import Hash

def create(request: schemas.User, db: Session):
    new_user:models.User = models.User(name=request.name,
                                       email=request.email,
                                       password=Hash.hash_pwd(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get(db: Session):
    users:list = db.query(models.User).all()
    return users

def get_single(id: int, db: Session):
    user:models.User = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with the id of {id} not found")
    else:
        return user
    
def delete(id: int, db: Session):
    user = db.query(models.User).filter(models.User.id == id)
    if not user.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with the id of {id} not found")
    else:
        user.delete(synchronize_session=False)
        db.commit()
    return 'deleted successfully'

def update(id: int, request: schemas.User, db: Session):
    user = db.query(models.User).filter(models.User.id == id)
    if not user.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with the id of {id} not found")
    else:
        user.update({'name': request.name, 'email': request.email, 'password': Hash.hash_pwd(request.password)},synchronize_session=False)
        db.commit()
    return 'updated successfully'