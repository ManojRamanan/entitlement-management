import fastapi

from app.repository.repository import SessionDep
from sqlalchemy import text

from ..models.Entitlement import Entitlement
import json

router = fastapi.APIRouter(
    prefix="/entitlement",
    tags=["entitlement"]
)



@router.post("/")
def ping(entitlement: Entitlement, session: SessionDep):

    session.add(entitlement)
    session.commit()
    session.refresh(entitlement)
    
    return entitlement



@router.get("/")
async def search_entitlement(session: SessionDep,id:int = None, orderNumber:str = None):


    sql_text = " select * from entitlement "

    if id:

       sql_text = sql_text + "where id = :id" 

    if id and orderNumber:

        sql_text = sql_text + " and orderNumber = "+orderNumber

    if not id and orderNumber:

        sql_text = sql_text + "where orderNumber = "+orderNumber

    sql_text = text(sql_text)

    rows = session.exec(sql_text,params={"id":id}).all()

    return [dict(row._mapping) for row in rows]
