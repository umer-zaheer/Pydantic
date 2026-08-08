from pydantic import BaseModel , Field , field_validator
from typing import Optional , List , Dict

class Uzer(BaseModel):
    id: int
    name: str = Field(min_length=6,max_length=10)
    age: int = Field(...,ge=18,description="Age of user",examples=[21])
    posts: List[str]
    cart: Dict[str,int]
    username: str

    @field_validator("username")
    def username_len(cls,v):
        if len(v) < 4:
            raise ValueError("Username must be at least 4 characters")
        return v


input = {
    "id":10,
    "name":"umarzah",
    "age":25,
    "posts":["abc","def"],
    "cart":{"a": 18,"b": 12},
    "username":"abcde"
    }

user = Uzer(**input)

print(user)