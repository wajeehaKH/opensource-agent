from fastapi import FastAPI

from app.api.repositories import router as repository_router
from app.api.issues import router as issue_router


app = FastAPI(
    title="Open Source Contribution Agent",
    version="0.1.0"
)

app.include_router(repository_router)
app.include_router(issue_router)


@app.get("/")
def health():

    return {
        "status": "ok",
        "service": "opensource-agent"
    }
