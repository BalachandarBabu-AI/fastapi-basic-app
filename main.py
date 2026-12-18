from fastapi import FastAPI

app = FastAPI(title="Basic FastAPI App", version="1.0.0")


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI"}


@app.get("/greet/{name}")
def greet_user(name: str, role: str | None = None):
    payload = {"greeting": f"Hello, {name}!"}
    if role:
        payload["role"] = role
    return payload