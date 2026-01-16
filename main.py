from fastapi import FastAPI
from blog import models
from blog.database import engine
from blog.routers import blog, user, authentication

app:FastAPI = FastAPI()

models.Base.metadata.create_all(bind=engine)

#for blog       
app.include_router(blog.router)

#for user
app.include_router(user.router)

#for login
app.include_router(authentication.router)