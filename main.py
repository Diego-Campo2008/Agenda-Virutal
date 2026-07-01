from fastapi import FastAPI
from rutas import api as p
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.include_router(p.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)