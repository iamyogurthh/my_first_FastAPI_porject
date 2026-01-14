from pydantic import BaseModel

#Blog Schemas
class Blog(BaseModel):
    title: str
    body: str
    
class BlogResponse(Blog):
    class Config():
      form_attribute = True

#User Schemas
class User(BaseModel):
    name: str
    email: str
    password: str
    
class UserResponse(BaseModel):
    name: str
    email: str
    class Config():
        form_attribute = True