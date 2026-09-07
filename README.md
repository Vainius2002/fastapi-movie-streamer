# Movie Streamer

A small FastAPI app that lets you watch movies stored on a PC dir from any device over network.

## What it does

- Lists movies from a folder on disk, with a basic search box
- Streams video with real range-request support, so seeking actually works instead of the browser downloading the whole file first
- Everything under `/movies` is login-gated — no valid session, no access

## Stack

FastAPI, SQLAlchemy + SQLite, Jinja2 for server-rendered pages (no frontend framework — kept deliberately simple so an old console browser can still render it).

## Authentication

This app has no login of its own. It delegates that to a separate service, [`auth`](https://github.com/Vainius2002/local-auth):

1. An unauthenticated request to `/movies` redirects to `auth`'s `/authorize`.
2. After logging in there, `auth` redirects back to this app's `/callback` with a one-time code.
3. `/callback` exchanges that code with `auth`'s `/token` endpoint for the user's identity, creates a local user record if needed, opens a session, and sets a cookie.

Both services need to be running for login to work.

## Running it

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in real values:

```
DATABASE_URL=sqlite:////absolute/path/to/instance/movies.db
TEMPLATES_DIR=/absolute/path/to/app/templates
STATIC_DIR=/absolute/path/to/app/static
MOVIES_DIR=/absolute/path/to/your/movies/folder
AUTH_SERVICE_URL=https://127.0.0.1:6969
APP_URL=https://127.0.0.1:4200
```

Run migrations:

```bash
alembic upgrade head
```

Generate a self-signed cert if you don't already have one:

```bash
openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes
```

Then:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 4200 --ssl-keyfile=key.pem --ssl-certfile=cert.pem
```

Browsers will flag the self-signed certificate as untrusted; that's expected for local use.

## Known limitations

- Plays back cleanly in-browser only if the file is `.mp4` with H.264 video and AAC audio. A lot of `.mkv` rips use AC3/DTS audio, which browsers can't decode — those need a quick `ffmpeg` remux first (video copied as-is, audio re-encoded to AAC).
- No subtitle support in the browser player. Muxing subtitles into the video file doesn't make browsers display them — that'd need a separate `.vtt` file plus a `<track>` element, which isn't built yet.
