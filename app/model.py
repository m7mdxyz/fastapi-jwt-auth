from typing import Optional
from pydantic import BaseModel, Field, EmailStr

class PostSchema(BaseModel):
    id: int = Field(default=None)
    title: str = Field(default=None)
    content: str = Field(default=None)
    class Config:
        json_schema_extra = {
            "post_demo": {
                "title": "some title about animals",
                "content": "some content about animals",
            }
        }


class UserSchema(BaseModel):
    full_name: str = Field(default=None)
    email: EmailStr = Field(default=None)
    password: str = Field(default=None)
    is_admin: bool = Field(default=False)
    avatar: Optional[str] = Field(default=None)
    class Config:
        json_schema_extra = {
            "user_demo": {
                "full_name": "m7md",
                "email": "m7md@email.com",
                "password": "123123",
                "is_admin": False
            }
        }
        

class UserLoginSchema(BaseModel):
    email: EmailStr = Field(default=None)
    password: str = Field(default=None)
    class Config:
        json_schema_extra = {
            "user_demo": {
                "email": "m7md@email.com",
                "password": "123123"
            }
        }