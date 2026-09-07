from fastapi.responses import RedirectResponse
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes.callback import router as callback
from app.routes.movies import router as movies
from app.routes.hello import router as hello


from app.config import STATIC_DIR

app = FastAPI()



app.include_router(callback)
app.include_router(movies)
app.include_router(hello)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
