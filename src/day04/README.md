# Day 04 — Updating and deleting Todo items

Today I extended the Todo API workflow to exercise updating and deleting existing Todo items with `PUT` and `DELETE` requests.

## What changed

- Used `PUT /todos/{todo_id}` to update an existing Todo.
- Retrieved the Todo list after the update to inspect the changed item.
- Used `DELETE /todos/{todo_id}` to remove the updated Todo.
- Retrieved the Todo list again to confirm that the item was removed.
- Sent a `PUT` request with incorrect dictionary keys and inspected the **422 Unprocessable Entity** response.
- Tried to update and delete a non-existent Todo ID and inspected the **404 Not Found** responses.
- Kept the requests in a sequential test suite because later requests depend on the state changes made by earlier ones.

## Materials

- [`main.ipynb`](main.ipynb) — request examples, implementation notes, and displayed responses.
- [`project/`](project/) — FastAPI application, Todo routes, and local server helper.
- [`project/routes/todo/`](project/routes/todo/) — FastAPI todo router.

## Run

Open `main.ipynb` in Jupyter and run its cells from top to bottom. The API is local and stores Todo items in memory; restart the kernel before a fresh run if you want to restore the initial five items.
