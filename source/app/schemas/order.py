from typing import Optional
from pydantic import BaseModel, Field


class Order(BaseModel):
    id: int = Field(..., description="The unique identifier for the order")
    item_name: str = Field(..., description="The name of the item ordered")
    quantity: int = Field(..., description="The quantity of the item ordered")
    price: float = Field(..., description="The price of the item ordered")
    status: str = Field(..., description="The status of the order (e.g., pending, completed)")


class OrderCreate(BaseModel):

    item_name: str = Field(..., description="The name of the item ordered")
    quantity: int = Field(..., description="The quantity of the item ordered", ge=1)
    price: float = Field(..., description="The price of the item ordered", ge=0.0)


class OrderUpdate(BaseModel):
    item_name: Optional[str] = Field(..., description="The name of the item ordered")
    quantity: Optional[int] = Field(..., description="The quantity of the item ordered", ge=1)
    price: Optional[float] = Field(..., description="The price of the item ordered", ge=0.0)
    status: Optional[str] = Field(..., description="The status of the order (e.g., pending, completed)")


class OrderResponse(BaseModel):
    message: str = Field(..., description="Response message")
    order: Optional[Order] = Field(..., description="The order details")

class OrdersResponse(BaseModel):
    message: str = Field(..., description="Response message")
    orders: list[Order] = Field(..., description="List of all orders")


class ErrorResponse(BaseModel):
    detail: str = Field(..., description="Error message")


class OrderStatusUpdate(BaseModel):
    status: str = Field(..., description="The new status of the order (e.g., pending, completed)")


class OrderStatusResponse(BaseModel):
    message: str = Field(..., description="Response message")
    order: Order = Field(..., description="The order details with updated status")


class OrderDeleteResponse(BaseModel):
    message: str = Field(..., description="Response message")
    order_id: int = Field(..., description="The ID of the deleted order")


class OrderNotFoundResponse(BaseModel):
    detail: str = Field(..., description="Error message indicating that the order was not found")
