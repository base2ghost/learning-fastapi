# Day 03 — Creating Todo items with POST

Today I extended the in-memory Todo API with a `POST` endpoint and used the notebook to inspect valid and invalid requests.

## What changed

- Added `POST /todos`, returning **201 Created** when a Todo is added.
- Tried to Add a Pydantic `Todo` model so FastAPI validates request bodies and serializes Todo responses, but it was unsuccessful.

## Materials

- [`main.ipynb`](main.ipynb) — request examples, implementation notes, and displayed responses.
- [`project/`](project/) — FastAPI application, Todo model, routes, and local server helper.

## Run

Open `main.ipynb` in Jupyter and run its cells from top to bottom. The API is local and stores Todo items in memory; restart the kernel before a fresh run if you want to restore the initial five items.
