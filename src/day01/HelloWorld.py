
from fastapi import FastAPI

api = FastAPI()

# To define endpoints we have to specify http methods:
# GET, POST, PUT, DELETE

@api.get('/')
def index(): # Homepage
    json: dict[str, str] = {
        'message': 'Hello World!'
    }
    return json
