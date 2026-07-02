from fastapi.routing import APIRouter
from fastapi import Depends
from fastapi.responses import JSONResponse
from app.db import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from app.mappers.event import get_events_mapper


event_router = APIRouter(
    prefix="/events",
    tags=["Events"],
    dependencies=[
        Depends(get_session)
    ]
)


@event_router.get(
    path="/",
    summary="",
    description=""
)
async def get_events(
    session: AsyncSession = Depends(get_session)
):
    events = await get_events_mapper(session)
    results = [
        dict(
            id=event.id, 
            event_type=event.event_type,
            payload=event.payload
        ) for event in events
    ]
    return JSONResponse(
        results
    )
