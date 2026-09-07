from fastapi import APIRouter, HTTPException, Request, Depends
from fastapi.responses import FileResponse
from fastapi.templating import Jinja2Templates
import os
from app.dependencies import get_current_user
from app.models.users import User
from app.config import TEMPLATES_DIR, MOVIES_DIR


movies_dir = MOVIES_DIR

templates = Jinja2Templates(directory=TEMPLATES_DIR)



router = APIRouter()


@router.get("/movies")
def list_movies(request: Request, user : User=Depends(get_current_user), q: str = None):
    matches = []
    for file in os.listdir(movies_dir):
        if file.endswith((".mp4", ".mkv")):
            matches.append(file)

    if q:
        filtered = []
        for file in matches:
            if q.lower() in file.lower():
                filtered.append(file)
        matches = filtered

    return templates.TemplateResponse(request, "movies.html", {"movies": matches, "q": q})

@router.get("/movies/stream/{filename}")
def stream_movie(filename: str, user : User=Depends(get_current_user)):
    if filename not in os.listdir(movies_dir):
        raise HTTPException(status_code=404, detail="Movie not found")

    path = os.path.join(movies_dir, filename)
    return FileResponse(path, media_type="video/mp4")
