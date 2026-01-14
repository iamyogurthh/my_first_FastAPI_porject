from fastapi import FastAPI, Depends, status, Response, HTTPException
from . import schemas, models
from .database import engine, SessionLocal
from sqlalchemy.orm import Session
from .schemas import BlogResponse
from typing import List
from .hashing import Hash

app:FastAPI = FastAPI()

models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
 
#for blog       
@app.post('/blog',status_code=status.HTTP_201_CREATED, tags=['blogs'])
def create(request: schemas.Blog, db: Session = Depends(get_db)) -> BlogResponse:
    new_blog:models.Blog = models.Blog(title=request.title,
                           body=request.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

@app.delete('/blog/{id}',status_code=status.HTTP_204_NO_CONTENT, tags=['blogs'])
def destroy(id:int, db:Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with the id of {id} is not found.")
    else:
        blog.delete(synchronize_session=False)
        db.commit()
    return 'deleted successfully'

@app.put('/blog/{id}',status_code=status.HTTP_202_ACCEPTED, tags=['blogs'])
def update(id:int, request:schemas.Blog, db:Session = Depends(get_db)) -> str | dict:
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found.")
    
    else: 
        blog.update({'title': request.title, 'body': request.body}, synchronize_session=False)
        db.commit()
    return 'updated successfully'

@app.get('/blog',response_model=List[schemas.BlogResponse], tags=['blogs'])
def all(db: Session = Depends(get_db))-> List[schemas.BlogResponse]:
    blogs: list= db.query(models.Blog).all()
    return blogs

@app.get('/blog/{id}',status_code=status.HTTP_200_OK, response_model=schemas.BlogResponse, tags=['blogs'])
def show(id:int, response:Response, db:Session = Depends(get_db)) -> BlogResponse | dict:
    blog: models.Blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Blog with the id {id} is not available.')
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detail': f'Blog with the id {id} is not available.'}
    return blog

#for user
@app.post('/user', response_model=schemas.UserResponse, tags=['users'])
def create_user(request:schemas.User, db:Session = Depends(get_db)) -> dict:
   
    new_user:models.User = models.User(name=request.name,
                                       email=request.email,
                                       password=Hash.hash_pwd(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get('/user',response_model=List[schemas.User], tags=['users'])
def get_users(db:Session = Depends(get_db)) -> List[schemas.User]:
    users:list = db.query(models.User).all()
    return users

@app.get('/user/{id}', response_model=schemas.UserResponse, tags=['users'])
def get_user(id: int, db:Session = Depends(get_db)) -> dict | str:
    user:models.User = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with the id of {id} not found")
    else:
        return user
    
@app.delete('/user/{id}',status_code=status.HTTP_204_NO_CONTENT, tags=["users"])
def delete_user(id: int, db:Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id)
    if not user.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with the id of {id} not found")
    else:
        user.delete(synchronize_session=False)
        db.commit()
    return 'deleted successfully'

@app.put('/user/{id}',status_code=status.HTTP_202_ACCEPTED, tags=['users'])
def update_user(id:int, request:schemas.User, db:Session = Depends(get_db)) -> str | dict:
    user = db.query(models.User).filter(models.User.id == id)
    if not user.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with the id of {id} not found")
    else:
        user.update({'name': request.name, 'email': request.email, 'password': Hash.hash_pwd(request.password)},synchronize_session=False)
        db.commit()
    return 'updated successfully'