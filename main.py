from fastapi import FastAPI
from routers.auth_routes import router as auth_router
from routers.users import router as users_router
from routers.books import router as books_router
app = FastAPI()
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(books_router)
