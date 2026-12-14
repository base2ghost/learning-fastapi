# Include modules
from fastapi import FastAPI, APIRouter
from os import system

# Include routes
from routes.todo import route

# Include project settings
from project import Project as project

# Create API
api = FastAPI(title=project.name, version=project.version)

# routes
routes: list[APIRouter] = [
    route
]

# Include routers
for router in routes:
    api.include_router(router)

# Run API
def run_api():
    system("fastapi dev API.py --port 8000")

if __name__ == '__main__':
    run_api()