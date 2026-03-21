import pytest

from src.main.api.db.engine import SessionLocal, engine
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.request_dto.create_user_request import CreateUserRequest

@pytest.fixture(scope='function')
def db_session():
    conn = engine.connect()
    trx = conn.begin()
    session = SessionLocal(bind=conn)
    try:
        yield session
    finally:
        session.close()
        trx.rollback()
        conn.close()


@pytest.fixture
def invalid_account_id(api_manager, created_obj) -> int:
    deleted_user_request = RandomModelGenerator.generate(CreateUserRequest)
    deleted_user = api_manager.admin_steps.create_user(deleted_user_request)
    deleted_account = api_manager.user_steps.create_account(deleted_user_request)

    api_manager.admin_steps.delete_user(deleted_user.id)
    created_obj.remove(deleted_user)

    return deleted_account.id