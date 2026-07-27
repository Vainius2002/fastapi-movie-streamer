# Movie Streamer

A small FastAPI app that lets you watch movies stored on a PC dir from any device over network.

## What it does

- Lists movies from a folder on disk, with a basic search box
- Streams video with real range-request support, so seeking actually works instead of the browser downloading the whole file first
- Everything under `/movies` is login-gated — no valid session, no access
- Passwords are hashed with bcrypt, sessions are signed JWTs stored in an httponly cookie

## Stack

FastAPI, SQLAlchemy + SQLite, Jinja2 for server-rendered pages (no frontend framework — kept deliberately simple so an old console browser can still render it), passlib/bcrypt for password hashing, PyJWT for the session tokens.

## Running it

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in real values:

```
JWT_SECRET=some-long-random-string
DATABASE_URL=sqlite:////absolute/path/to/instance/movies.db
TEMPLATES_DIR=/absolute/path/to/app/templates
STATIC_DIR=/absolute/path/to/app/static
MOVIES_DIR=/absolute/path/to/your/movies/folder
```

Then:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Heads up: there's no signup page

Every route under `/movies` requires a logged-in user, but there's no self-registration endpoint anywhere in this project — the account I use locally was created by hand and isn't part of the repo. On a fresh clone, the `users` table is empty, so login will just fail for everyone. Two options:

**Create a user yourself** — open a Python shell in the project root:
```python
from app.db import sessionLocal
from app.models.register import User
from app.services.auth import hash_password

db = sessionLocal()
db.add(User(username="yourname", password=hash_password("yourpassword")))
db.commit()
```

**Or skip auth entirely for local testing** — in `app/routes/movies.py`, change:
```python
router = APIRouter(dependencies=[Depends(get_current_user)])
```
to:
```python
router = APIRouter()
```
That drops the login requirement completely. Fine for poking around locally, not something to leave on if this is ever reachable outside your own machine.

## Known limitations

- Plays back cleanly in-browser only if the file is `.mp4` with H.264 video and AAC audio. A lot of `.mkv` rips use AC3/DTS audio, which browsers can't decode — those need a quick `ffmpeg` remux first (video copied as-is, audio re-encoded to AAC).
- No subtitle support in the browser player. Muxing subtitles into the video file doesn't make browsers display them — that'd need a separate `.vtt` file plus a `<track>` element, which isn't built yet.
