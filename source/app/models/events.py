import logging
import asyncio
import json
from typing import cast
from app.db import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import types
from datetime import datetime
from sqlalchemy import event
from sqlalchemy.engine.base import Connection
from sqlalchemy.orm.mapper import Mapper
from app.db import async_session


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class Event(Base):
    """ Represents events table in database """

    __tablename__ = "events"

    id: Mapped[int] = mapped_column(types.Integer, primary_key=True, index=True)
    event_type: Mapped[str] = mapped_column(types.String, nullable=True)
    payload: Mapped[str] = mapped_column(types.JSON, nullable=True)
    created_by: Mapped[str] = mapped_column(types.String, nullable=True)
    timestamp: Mapped[datetime] = mapped_column(types.DateTime, default=datetime.now)


@event.listens_for(Event, 'after_insert')
def receive_after_insert(
    mapper: Mapper, 
    connection: Connection, 
    event_table: Event
) -> None:
    """ Recieve order event """

    logging.info(f"Recieved New Event Id: {event_table.id} Type: {event_table.event_type} Time: {event_table.timestamp}")

    async def update_order_status():
        await asyncio.sleep(1)  # Simulate some processing delay
        
        from app.services.order import update_order
        from app.schemas.order import OrderUpdate

        payload: dict = cast(dict, event_table.payload)
        logger.info(f"Order ID Update Event {payload['order_id']} with status {payload['order_status']}")

        async with async_session() as session:
            await update_order(payload['order_id'], OrderUpdate(
                item_name=None,
                quantity=None,
                price=None,
                status="complete"
            ), session=session)
    try:
        loop = asyncio.get_running_loop()
        loop.create_task(update_order_status())
    except RuntimeError:
        logger.error("No running event loop. Cannot create task for updating order status.")

