from pydantic import BaseModel
from datetime import datetime

class   Post(BaseModel):
    created_at: datetime



po = Post(
    created_at= datetime(2024,3,15,14,30)
)