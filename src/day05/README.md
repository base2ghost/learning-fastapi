# Day 05 — Creating, updating, and deleting Todo items

Today I expanded the Todo API exercises to cover the full basic CRUD workflow using `GET`, `POST`, `PUT`, and `DELETE` requests. I also explored how the API handles invalid request bodies and Todo IDs that do not exist.

## What changed

- Retrieved the initial Todo list with `GET /todos`.
- Created a Todo with `POST /todos`, sending its data as a JSON request body.
- Retrieved the list again to inspect the newly created Todo.
- Deleted a Todo with `DELETE /todos/{todo_id}` and checked the list afterward.
- Updated the `name` field of an existing Todo with `PUT /todos/{todo_id}` and inspected the updated list.
- Sent an update body containing unexpected field names to examine the API's validation behavior.
- Tried to update and delete a non-existent Todo ID and inspected the resulting error responses.
- Sent incomplete `POST` bodies, first omitting `desc` and then omitting `name`, to explore required-field validation.
- Kept the requests in a sequential test suite because each request can change the in-memory Todo list and affect later requests.

## Materials

- [`main.ipynb`](main.ipynb) — request examples, implementation notes, and displayed responses.
- [`project/`](project/) — FastAPI application, Todo models, routes, and local server helper.
- [`project/api/routes/todo/`](project/api/routes/todo/) — Todo API endpoints and in-memory Todo data.

## Run

Open `main.ipynb` in Jupyter and run its cells from top to bottom. The API is local and stores Todo items in memory. Since the request sequence creates, deletes, and updates items, restart the Jupyter kernel before a fresh run if you want to restore the initial five Todo items.
