from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, SQLAlchemyError


async def integrity_error_handler(
    _request: Request, _exc: IntegrityError
) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={"detail": "A record with the supplied unique value already exists."},
    )


async def sqlalchemy_error_handler(
    _request: Request, _exc: SQLAlchemyError
) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content={"detail": str(_exc)},
    )

async def http_exception_handler(
    _request: Request, _exc: HTTPException
) -> JSONResponse:
    return JSONResponse(
        status_code=_exc.status_code,
        content={"detail": _exc.detail},
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(IntegrityError, integrity_error_handler)
    app.add_exception_handler(SQLAlchemyError, sqlalchemy_error_handler)
    app.add_exception_handler(HTTPException, http_exception_handler)