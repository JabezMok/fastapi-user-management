import pytest
from app.models import User
from app.services import UserService

@pytest.fixture
def temp_data_file(tmp_path):
    """Create a temporary JSON file for isolated testing."""
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")  # start with empty list
    return str(temp_file)

@pytest.fixture
def user_service(temp_data_file):
    """Fixture to create a fresh UserService for each test."""
    return UserService(data_file=temp_data_file)

# SUCCESS CASES
def test_add_user_success(user_service):
    user = User(id=1, name="Alice Smith", email="alice@example.com")
    result = user_service.add_user(user)
    assert result == user

    # Verify it was saved correctly
    data = user_service.get_all_users()
    assert len(data) == 1
    assert data[0]["name"] == "Alice Smith"

def test_delete_user_success(user_service):
    # Add a user first
    user = User(id=1, name="Bob Taylor", email="bob@example.com")
    user_service.add_user(user)

    # Delete it
    result = user_service.delete_user(1)
    assert result is True
    assert user_service.get_all_users() == []

# INVALID CASES
def test_add_user_with_duplicate_id(user_service):
    user1 = User(id=1, name="Chris Brown", email="chris@example.com")
    user2 = User(id=1, name="Chris Green", email="chris.green@example.com")

    user_service.add_user(user1)
    with pytest.raises(ValueError, match="already exists"):
        user_service.add_user(user2)

def test_delete_nonexistent_user(user_service):
    with pytest.raises(ValueError, match="not found"):
        user_service.delete_user(999)
