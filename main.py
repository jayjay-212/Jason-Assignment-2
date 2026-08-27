from fastapi import FastAPI

from routes.assignments import router as assignment_router

app = FastAPI(title="Assignment API")


app.include_router(assignment_router)