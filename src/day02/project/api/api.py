# Include modules
from fastapi import FastAPI, APIRouter
from os import system

import threading
import time
import uvicorn

# Include project settings
from project import __version__, __name__, __author__

# Include routes
from .routes import route

# Create API
api = FastAPI(title=__name__, version=__version__)

# routes
routes: list[APIRouter] = [
    route
]

# Include routers
for router in routes:
    api.include_router(router)

# Run API
# def run_api():
#     system("fastapi dev API.py --port 8000")

class APIServer:
    def __init__(
        self,
        api = api,
        host: str = "127.0.0.1",
        port: int = 8000,
        startup_timeout: float = 10,
        server_timeout = 5
    ) -> None:
        self.app = api
        self.host = host
        self.port = port
        self.startup_timeout = startup_timeout
        self.server_timeout = server_timeout

        self.server: uvicorn.Server | None = None
        self.thread: threading.Thread | None = None

    def start(self) -> None:
        if self.thread is not None and self.thread.is_alive():
            print(f"API is already running at http://{self.host}:{self.port}")
            return

        config = uvicorn.Config(
            self.app,
            host=self.host,
            port=self.port,
            log_level="warning",
        )

        self.server = uvicorn.Server(config)
        self.thread = threading.Thread(
            target=self.server.run,
            daemon=True,
        )

        self.thread.start()

        deadline = time.monotonic() + self.startup_timeout

        while not self.server.started:
            if not self.thread.is_alive():
                raise RuntimeError("Uvicorn failed to start.")

            if time.monotonic() >= deadline:
                self.server.should_exit = True
                self.thread.join(timeout=self.server_timeout)
                raise TimeoutError("Timed out while starting the API server.")

            time.sleep(0.05)

        print(f"API is running at http://{self.host}:{self.port}")

    def stop(self) -> None:
        if self.server is None or self.thread is None:
            print("API server is not running.")
            return

        if not self.thread.is_alive():
            print("API server is already stopped.")
            return

        self.server.should_exit = True
        self.thread.join(timeout=self.server_timeout)

        if self.thread.is_alive():
            raise TimeoutError(f"API server did not stop within {self.server_timeout} seconds.")

        print("API server stopped.")

if __name__ == '__main__':
    # run_api()
    print('Loaded:',__name__)