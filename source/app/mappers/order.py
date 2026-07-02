from typing import Optional
from app.models.orders import Order
from app.schemas.order import OrderCreate, OrderUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete, update


async def create_order_mapper(order: OrderCreate, session: AsyncSession) -> Order:
    # Logic to create a new order in the database
    new_order = Order(
        item_name=order.item_name,
        quantity=order.quantity,
        price=order.price,
        status="Pending"
    )
    session.add(new_order)
    await session.commit()
    await session.refresh(new_order)
    return new_order


async def get_all_orders_mapper(session: AsyncSession) -> list[Order]:
    stmt = select(Order).order_by(Order.id)
    result = await session.execute(stmt)
    orders = result.scalars().all()
    return list(orders)


async def get_order_mapper(id: int, session: AsyncSession) -> Optional[Order]:
    stmt = select(Order).where(Order.id == id)
    result = await session.execute(stmt)
    order = result.scalars().first()
    return order

async def delete_order_mapper(id: int, session: AsyncSession) -> None:
    stmt = delete(Order).where(
        Order.id == id
    )
    await session.execute(stmt)
    await session.commit()


async def update_order_mapper(o: OrderUpdate, id: int, session: AsyncSession) -> None:
    stmt = update(Order).values(
        **o.model_dump(
            exclude_none=True
        )
    ).where(
        Order.id == id
    )
    await session.execute(stmt)
    await session.commit()
