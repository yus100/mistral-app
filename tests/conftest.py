import pytest
from unittest.mock import Mock, patch
from fastapi.testclient import TestClient


@pytest.fixture
def mock_model_runner():
    """mock the model runner to avoid loading the actual model"""
    with patch("app.quiz_service.model_runner") as mock:
        yield mock


@pytest.fixture
def client():
    """create a test client with mocked model"""
    with patch("app.main.model_runner"):
        from app.main import app
        with TestClient(app) as test_client:
            yield test_client

