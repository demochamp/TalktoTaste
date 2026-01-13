from fastapi import APIRouter
from app.config import database
from app.models.user_model import User

router = APIRouter()

# Collection reference
user_collection = database.get_collection("users")


@router.post("/users")
async def create_user(user: User):
    """
    Create a new user
    """
    result = await user_collection.insert_one(user.dict())
    return {
        "message": "User created successfully",
        "id": str(result.inserted_id)
    }


@router.get("/users")
async def get_users():
    """
    Get all users
    """
    users = []
    cursor = user_collection.find()

    async for document in cursor:
        document["_id"] = str(document["_id"])
        users.append(document)

    return users
