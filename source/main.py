from fastapi import FastAPI
from app.router import order_router
from app.routers.events import event_router


app = FastAPI(
    title="Order Management API",
    description="API for managing orders",
    version="1.0.0",
    contact={
        "name": "Atul Mishra",
        "email": "atulm3@hexaware.com",
        "url": "https://example.com/contact",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
)

app.include_router(order_router)
app.include_router(event_router)
