from fastapi import FastAPI, Depends, HTTPException
from app.models import User
from app.services import UserService
from app.dependencies import get_user_service
from app.logger import logger

# Initialize app
app = FastAPI(title="User Management API")

@app.get("/")
def root():
    return {"message": "User Management API is running"}

@app.get("/users")
def get_users(user_service: UserService = Depends(get_user_service)):
    # Fetch all users
    try:
        users = user_service.get_all_users()
        return users
    except Exception as e:
        logger.error(f"Error fetching users: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

@app.post("/users")
def create_user(user: User, user_service: UserService = Depends(get_user_service)):
    # Add a new user if not exists
    try:
        new_user = user_service.add_user(user)
        logger.info(f"User created: {new_user.id}")
        return new_user
    except ValueError as ve:
        logger.warning(f"User creation failed: {ve}")
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        logger.error(f"Error creating user: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

@app.delete("/users/{user_id}")
def delete_user(user_id: int, user_service: UserService = Depends(get_user_service)):
    # Delete user by ID
    try:
        user_service.delete_user(user_id)
        logger.info(f"User deleted: {user_id}")
        return {"detail": "User deleted successfully"}
    except ValueError as ve:
        logger.warning(f"User deletion failed: {ve}")
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        logger.error(f"Error deleting user: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


