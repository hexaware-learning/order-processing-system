from fastapi.routing import APIRouter
from fastapi import Depends
from app.schemas.order import OrderCreate, OrderResponse, OrdersResponse
from app.services import order as order_service
from app.settings import get_settings, Settings
from app.db import get_session
from sqlalchemy.ext.asyncio import AsyncSession


order_router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
    responses={
        404: {"description": "Not found"},
        401: {"description": "Unauthorized"}
    },
    dependencies=[
        Depends(get_settings),
        Depends(get_session)
    ]
)


@order_router.post(
    path="/", 
    summary="Create a new order", 
    description="Create a new order with the provided details.",
    responses={
        201: {"description": "Order created successfully"},   
    }
)
async def create_order(
    order: OrderCreate, 
    settings: Settings = Depends(get_settings), 
    session: AsyncSession = Depends(get_session)
):
    new_order = await order_service.create_order(order, session)
    return OrderResponse(message="Order created successfully", order=new_order)


@order_router.get(
    path="/", 
    summary="Get all orders", 
    description="Retrieve a list of all orders."
)
async def get_orders(
    settings: Settings = Depends(get_settings),
    session: AsyncSession = Depends(get_session)
):
    orders = await order_service.get_all_orders(session)
    return OrdersResponse(message="List of all orders", orders=orders)


@order_router.delete(
    path="/{id}",
    summary="Deletes an order",
    description="Deletes an order with provided order Id"
)
async def delete_order(
    id: int,
    session: AsyncSession = Depends(get_session)
):
    await order_service.delete_order(id=id, session=session)
    return OrderResponse(message="Order deleted successully", order=None)
