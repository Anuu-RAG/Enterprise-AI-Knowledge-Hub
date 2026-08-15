from fastapi import Depends, FastAPI

from backend.auth.dependencies import get_current_user
from backend.auth.routes import router as auth_router


app = FastAPI(
    title="Enterprise AI Knowledge Hub",
    version="1.0.0"
)


app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "message": "Enterprise AI Knowledge Hub API",
        "status": "running"
    }


@app.get("/protected")
def protected_route(
    current_user: dict = Depends(get_current_user)
):

    return {
        "message": "You have access to this protected endpoint",
        "user": current_user["sub"],
        "role": current_user["role"]
    }