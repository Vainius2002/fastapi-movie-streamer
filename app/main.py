from fastapi.responses import RedirectResponse
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes import hello, movies, login
from app.config import STATIC_DIR



app = FastAPI()


@app.exception_handler(401)
async def unauthorized_handler(request, exc):
    return RedirectResponse(url="/login")


app.include_router(hello.router)
app.include_router(movies.router)
app.include_router(login.router)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")