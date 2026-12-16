import os

from fastapi import FastAPI

APP_NAME = os.getenv("APP_NAME", "pete-bg-sample-app")

app = FastAPI(title=APP_NAME)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": f"Hello from {APP_NAME}"}
