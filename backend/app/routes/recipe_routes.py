from fastapi import APIRouter, HTTPException, Body
from bson import ObjectId
from app.config import database

router = APIRouter()

recipe_collection = database.get_collection("recipes")


# ✅ GET ALL RECIPES
@router.get("/recipes")
async def get_recipes():
    recipes = []
    async for recipe in recipe_collection.find():
        recipe["_id"] = str(recipe["_id"])
        recipes.append(recipe)
    return recipes


# ✅ GET RECIPE BY ID
# ✅ GET RECIPE BY ID (FIXED)
@router.get("/recipes/{id:length(24)}")
async def get_recipe_by_id(id: str):
    recipe = await recipe_collection.find_one({"_id": ObjectId(id)})
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    recipe["_id"] = str(recipe["_id"])
    return recipe

# ✅ UPDATE RECIPE
@router.put("/recipes/{id}")
async def update_recipe(
    id: str,
    updated_data: dict = Body(...)
):
    try:
        result = await recipe_collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": updated_data}
        )

        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Recipe not found")

        recipe = await recipe_collection.find_one({"_id": ObjectId(id)})
        recipe["_id"] = str(recipe["_id"])
        return recipe

    except Exception:
        raise HTTPException(status_code=400, detail="Invalid recipe ID")

@router.get("/recipes/search-by-title")
async def search_recipes(q: str):
    recipes = []
    cursor = recipe_collection.find({
        "title": {"$regex": q, "$options": "i"}
    })

    async for recipe in cursor:
        recipe["_id"] = str(recipe["_id"])
        recipes.append(recipe)

    return recipes
