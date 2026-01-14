from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
import uvicorn

app:FastAPI = FastAPI()

@app.get('/blog')
def index(limit: int = 10, published: bool = True, sort: Optional[str] = None) -> dict:
    #only get 10 published blogs
    if published:
        return {"data": f"{limit} published blogs from the db"}
    else: 
        return {"data": f"{limit} blogs from the db"}
    
@app.get('/blog/unpublished')
def unpublished() -> dict:
    return {"data":"All unpublished blogs"}

@app.get('/blog/{id}')
def show(id: int) -> dict:
    #fetch blog with id = id
    return {"data": id}

@app.get('/blog/{id}/comments')
def comments(id) -> dict:
    #fetch comments of blog with id = id
    return {"data": {"1","2"}}

#this is the blog model
class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool]

@app.post('/blog')
def create_blog(blog: Blog) -> dict:
    return {'data': f'Blog is created with the title as {blog.title}'}

# if __name__ == "__main__":
#     uvicorn.run(app,host='127.0.0.1',port=9000)