from fastapi import FastAPI

from app.exception.global_exception_handler import register_exception_handlers
from app.routes import entitlement_route, hello, license_route

app = FastAPI()
register_exception_handlers(app)


app.include_router(hello.router)
app.include_router(entitlement_route.router)
app.include_router(license_route.router)

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/ping")
def pong():
    return {"ping": "pong!"}