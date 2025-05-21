from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import files, users

app = FastAPI(
    title="File Storage Microservice 1"


)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(files.router)
app.include_router(users.router)

@app.get("/")
def read_root():
    return {"message": "File storage microservice running"}
