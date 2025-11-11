from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from src.nlp.semantic_search import search
from src.db.db import load_dataframe

router = APIRouter(prefix="/recommendations", tags=["recommendations"])

class RecoQuery(BaseModel):
    student_id: int
    query: str
    k: int = 5

@router.post("/semantic")
def semantic_recos(body: RecoQuery):
    hits = search(body.query, k=body.k)
    if not hits:
        return {"results": []}
    ids = ",".join(str(i) for i, _ in hits)
    mats = load_dataframe(f"SELECT id, title, topic, url FROM materials WHERE id IN ({ids})")
    scored = []
    score_map = {i:s for i, s in hits}
    for row in mats.to_dict(orient="records"):
        row["score"] = score_map.get(row["id"], 0.0)
        scored.append(row)
    scored.sort(key=lambda x: x["score"], reverse=True)
    return {"results": scored}