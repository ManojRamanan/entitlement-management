import fastapi

router = fastapi.APIRouter()

@router.get("/hello")
def read_hello():
    return {"Hello": "World"}