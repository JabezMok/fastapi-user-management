import json
from app.models import User

class UserService:
    # Service to manage user data stored in a JSON file

    def __init__(self, data_file: str = 'app/data.json'):
        self.data_file = data_file

    def _load_data(self):
        # Load user data from the JSON file
        try:
            with open(self.data_file, 'r') as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def _save_data(self, data):
        # Save updated user data
        with open(self.data_file, 'w') as file:
            json.dump(data, file, indent=4)

    def get_all_users(self):
        return self._load_data()
    
    def add_user(self, user: User):
        # Add a new user, raise error if user with same id exists, update data file
        data = self._load_data()
        if any(u['id'] == user.id for u in data):
            raise ValueError(f"User with id {user.id} already exists.")
        data.append(user.model_dump())
        self._save_data(data)
        return user

    def delete_user(self, user_id: int):
        # Delete user by id, raise error if not found, update data file
        data = self._load_data()
        new_data = [u for u in data if u['id'] != user_id]
        if len(new_data) == len(data):
            raise ValueError(f"User with id {user_id} not found.")
        self._save_data(new_data)
        return True