import logging
from typing import Any, List

import pytest

from src.main.api.managers.api_manager import ApiManager
from src.main.api.models.response_dto.create_user_response import CreateUserResponse

@pytest.fixture
def created_obj():
    objects: List[Any] = []
    yield objects
    clean_user(objects)


def clean_user(objects: List[Any]):
    api_manager = ApiManager(objects)
    for user in objects:
        if isinstance(user, CreateUserResponse):
            api_manager.admin_steps.delete_user(user.id)
        else:
            logging.warning(f"Error in delete user_id: {user.id}")