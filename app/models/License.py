from sqlmodel import Field, SQLModel

class License(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    licenseKey: str = Field(index=True)
    entitlementId: int = Field(index=True,foreign_key="entitlement.id") 