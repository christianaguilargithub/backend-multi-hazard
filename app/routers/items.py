from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_items():
    return {"items": ["earthquake", "flood", "typhoon"]}
