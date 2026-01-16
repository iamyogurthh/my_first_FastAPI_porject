from pydantic import BaseModel
from typing import List

#Blog Schemas
class Blog(BaseModel):
    title: str
    body: str
    
#User Schemas
class User(BaseModel):
    name: str
    email: str
    password: str

#User Schemas
class UserResponse(BaseModel):
    name: str
    email: str
    blogs: List[Blog] 
    
    class Config():
        form_attribute = True
        
#Blog Schemas        
class BlogResponse(BaseModel):
    title: str
    body: str
    creator: UserResponse
    
    class Config():
      form_attribute = True
      
#Login Schemas
class Login(BaseModel):
    username: str
    password: str
    

class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: str | None = None