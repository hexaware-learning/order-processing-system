import asyncio
import time
import logging

from app.schemas.order import OrderCreate, Order, OrderUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from app.mappers.order import create_order_mapper, get_all_orders_mapper, delete_order_mapper, update_order_mapper
from app.mappers.event import create_event_mapper
from app.schemas.event import EventCreate

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


async def create_order(order: OrderCreate, session: AsyncSession) -> Order:
    # Call the mapper function to create a new order
    new_order = await create_order_mapper(order, session)
    asyncio.create_task(create_event_mapper(
        EventCreate(event_type="order_create", payload={
            "order_id": new_order.id,
            "order_status": new_order.status
        })
    ))

    logging.info("order created successully.")
    return Order(
        id=new_order.id,
        item_name=new_order.item_name,
        quantity=new_order.quantity,
        price=new_order.price,
        status=new_order.status
    )


async def get_all_orders(session: AsyncSession) -> list[Order]:
    # Call the mapper function to get all orders
    start = time.perf_counter()

    orders = await get_all_orders_mapper(session)

    async def map_order(order: Order) -> Order:
        return Order(
            id=order.id,
            item_name=order.item_name,
            quantity=order.quantity,
            price=order.price,
            status=order.status
        )

    results = [await map_order(o) for o in orders]

    end = time.perf_counter()
    print(f"Time took: {end - start:.6f} seconds")

    return results


async def delete_order(id: int, session: AsyncSession) -> None:
    await delete_order_mapper(id, session)
    logger.info(f"Order deleted {id}")


async def update_order(id: int, o: OrderUpdate, session: AsyncSession):
    await update_order_mapper(
        o=o,
        id=id,
        session=session
    )
    return