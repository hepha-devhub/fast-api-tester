from fastapi import FastAPI

from app.routers import items, users

app = FastAPI(title="FastAPI Repo Demo")


@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(items.router)
app.include_router(users.router)

