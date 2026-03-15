from src.main.api.models.base_model import BaseModel
from src.main.api.models.user_role import UserRole


class CreateUserResponse(BaseModel):
    id: int
    username: str
    password: str
    role: UserRole