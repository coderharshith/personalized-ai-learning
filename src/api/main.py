from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.routers import students, recommendations

app = FastAPI(title="Learning Recommender API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(students.router)
app.include_router(recommendations.router)

@app.get("/")
def root():
    return {"ok": True, "service": "learning-recommender"}