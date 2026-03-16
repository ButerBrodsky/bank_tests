import pytest
from src.main.api.db.engine import SessionLocal, engine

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