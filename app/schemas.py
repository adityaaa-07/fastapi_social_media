from pydantic import BaseModel, EmailStr
from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional, Literal
from pydantic.types import conint    

#for sqlalchemy we create models and for pydantic we create schemas

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[str] = None


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

class Post(PostBase):
    id:int 
    created_at: datetime
    owner_id: int
    owner: UserOut

    model_config = ConfigDict(from_attributes=True) # convert sqlalchemy to pydantic

class Vote(BaseModel):
    post_id: int
    dir: Literal[0, 1]
    
class PostOut(BaseModel):
    Post: Post
    votes: int

    model_config = ConfigDict(from_attributes=True)