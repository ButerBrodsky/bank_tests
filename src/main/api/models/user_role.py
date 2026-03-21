from enum import Enum


class UserRole(str, Enum):
    ADMIN = "ROLE_ADMIN"
    USER = "ROLE_USER"
    CREDIT_SECRET = "ROLE_CREDIT_SECRET"
