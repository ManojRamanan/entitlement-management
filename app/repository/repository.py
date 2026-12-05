from typing import Annotated

from fastapi import Depends,FastAPI, HTTPException, Query

from sqlmodel import Field, SQLModel, Session, create_engine, select

postgresql_url = "postgresql://postgres:postgres@localhost/entitlement"
engine = create_engine(postgresql_url)

def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


