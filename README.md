<p align="center"><img src="docs/assets/banner.svg" width="100%" alt="Music App: First version of a Spotify music catalog tool"></p>

The first version of a music catalog tool, built in January 2024 with a FastAPI backend and an Angular front end in one repository. It searches artists on Spotify and saves their albums and songs in MySQL. Work continued in March 2024 as Mathison for CPM Tracks, split into [Music-Back](https://github.com/Fozzy3/Music-Back) and [Music-Front](https://github.com/Fozzy3/Music-Front).

> **Status:** finished in 2024. Kept as an archive; not maintained.

The most complete code is on the `database` branch. `master` only holds the first day of work: user CRUD endpoints, a Spotify album lookup and an empty Angular shell.

## What it does

On the `database` branch:

- Searches artists on the Spotify Web API and lists their albums and songs.
- Saves artists, albums and songs in MySQL (UPC, ISRC, copyrights, producers, links to other platforms) and checks for duplicates first.
- Validates the data before it is written.
- Angular screens with a loading state and dark mode.

## Stack

Python · FastAPI · SQLAlchemy with PyMySQL · MySQL · Angular · PrimeNG

## Run it

Untested since 2024. Back end: copy `back/.env.example` to `back/.env` and set `CLIENT_ID`, `CLIENT_SECRET`, `API_SPOTIFY` (Spotify) and `DATABASE_URL` (MySQL SQLAlchemy URL).

```bash
cd back
conda create --name music python=3.8
conda activate music
pip install -r requirements.txt
uvicorn app:app --reload          # http://localhost:8000
```

Front end:

```bash
cd front
npm install
npm start                         # ng serve
```

## Structure

```
back/
  app.py         FastAPI app
  routes/        endpoints
  services/      Spotify client
  models/        SQLAlchemy tables
  schemas/       Pydantic models
  config/        MySQL connection
front/           Angular app
```

## Credits

Carlos Mora and Daca1023.
