from src.main.api.models.base_model import BaseModel
from src.main.api.models.user_role import UserRole

class User(BaseModel):
    username: str
    role: UserRole

class LoginUserResponse(BaseModel):
    token: str
    user: User