# Day 03 — Creating Todo items with POST

Today I extended the in-memory Todo API with a `POST` endpoint and used the notebook to inspect valid and invalid requests.

## What changed

- Added a Pydantic `Todo` model so FastAPI validates request bodies and serializes Todo responses.
- Added `POST /todos`, returning **201 Created** when a Todo is added.
- Corrected the 1-based Todo lookup so `/todos/2` returns the second item.
- Kept the API server lifecycle in `APIServer` and exposed it through the API package.
- Updated the notebook's request runner to execute requests sequentially. This matters because creating a Todo changes the data returned by later requests.
- Added a small, separate package-import experiment under `tests/packaging/`.

## Materials

- [`main.ipynb`](main.ipynb) — request examples, implementation notes, and displayed responses.
- [`project/`](project/) — FastAPI application, Todo model, routes, and local server helper.
- [`tests/packaging/`](tests/packaging/) — a small experiment with package exports and `__all__`.

## Run

Open `main.ipynb` in Jupyter and run its cells from top to bottom. The API is local and stores Todo items in memory; restart the kernel before a fresh run if you want to restore the initial five items.
