from fastapi import FastAPI
from app.config import database
from fastapi.middleware.cors import CORSMiddleware
from app.routes.user_routes import router as user_router
from app.routes.recipe_routes import router as recipe_router

app = FastAPI(title="TalktoTaste API")

app.include_router(user_router, prefix="/api")
app.include_router(recipe_router, prefix="/api")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
def health_check():
    return {"status": "TalktoTaste backend is running"}

@app.get("/api/db-test")
async def db_test():
    collections = await database.list_collection_names()
    return {"collections": collections}

