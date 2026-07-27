from fastapi import APIRouter, Request, Form, HTTPException, Response
from fastapi.templating import Jinja2Templates
from app.db import sessionLocal
from app.models.register import User
from sqlalchemy import select
from app.services.auth import verify_password, create_access_token
from app.config import TEMPLATES_DIR

templates = Jinja2Templates(directory=TEMPLATES_DIR)

router = APIRouter()

@router.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse(request, "login.html")


@router.post("/login")
def receive_login(response: Response, username: str = Form(), password: str = Form()):
    with sessionLocal() as session:
        user = session.scalar(select(User).where(User.username == username))

        if not user or not verify_password(password, user.password):
            raise HTTPException(status_code=401, detail="Invalid username or password")
        
        token = create_access_token(user.id)
        response.set_cookie(key="access_token", value=token, httponly=True, max_age=60 * 60 * 24)
        return {"access_token" : token, "token_type" : "bearer"}
