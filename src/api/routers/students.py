from fastapi import APIRouter
from pydantic import BaseModel
from src.db.db import load_dataframe

router = APIRouter(prefix="/students", tags=["students"])

class StudentOut(BaseModel):
    id: int
    name: str | None = None
    email: str | None = None

@router.get("/", response_model=list[StudentOut])
def list_students():
    df = load_dataframe("SELECT id, name, email FROM students LIMIT 100")
    return df.to_dict(orient="records")