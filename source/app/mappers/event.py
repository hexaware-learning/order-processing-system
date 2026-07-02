from sqlalchemy.ext.asyncio import AsyncSession
from app.models.events import Event
from app.db import async_session
from sqlalchemy import select, desc
import logging
from app.schemas.event import EventCreate


logger = logging.getLogger()
logging.basicConfig(level=logging.INFO)


async def create_event_mapper(e: EventCreate) -> None:
    new_event = Event(
        event_type=e.event_type,
        payload=e.payload,
        created_by="atulm3@hexaware.com"
    )
    async with async_session() as session:
        session.add(new_event)
        await session.commit()
        logger.info(f"New event created, ID: {new_event.id}")


async def get_events_mapper(session: AsyncSession)-> list[Event]:
    stmt = select(Event).order_by(desc(Event.id))
    result = await session.execute(stmt)
    events = result.scalars().all()
    return list(events)


