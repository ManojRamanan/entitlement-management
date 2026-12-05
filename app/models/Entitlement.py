
from sqlmodel import Field, SQLModel


class Entitlement(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    orderNumber: str = Field(index=True)
