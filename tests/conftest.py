"""
Pytest Configuration and Fixtures
"""

import pytest
import os
import sys

# Ensure root workspace is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.core.database import Base, engine, SessionLocal


@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    """Initializes SQLite database tables for tests."""
    Base.metadata.create_all(bind=engine)
    yield
    # Keep database for inspection or clean up


@pytest.fixture
def client():
    """FastAPI TestClient instance."""
    with TestClient(app) as c:
        yield c


@pytest.fixture
def db_session():
    """Database session fixture."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
