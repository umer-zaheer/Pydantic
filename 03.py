from pydantic import BaseModel
from typing import Optional, List

class Address(BaseModel):
    street: str
    city: str

class User(BaseModel):
    name:str
    address: Address

address = Address(
    street="abc",
    city="lahore"
)
user = User(
    name="name",
    address= address
)

print(user)
class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List['Comment']] = None

Comment.model_rebuild()

comment = Comment(
    id=1,
    content="content",
    replies=[
        Comment(
            id=3,
            content="new"
        )
    ]
)