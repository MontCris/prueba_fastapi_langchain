from fastapi.routing import APIRouter

router = APIRouter(prefix="/sensors", tags=["sensors"])

@router.get("/")
async def read_sensors():
    return {"message": "List of sensors"}