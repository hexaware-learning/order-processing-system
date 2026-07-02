from app.db import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import types


class Order(Base):
    """Represents an order in the database."""
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(types.Integer, primary_key=True, index=True)
    item_name: Mapped[str] = mapped_column(types.String, index=True)
    quantity: Mapped[int] = mapped_column(types.Integer)
    price: Mapped[float] = mapped_column(types.DECIMAL(10, 2))
    status: Mapped[str] = mapped_column(types.String, default="Pending")

    def __repr__(self) -> str:
        return f"<Order(id={self.id}, item_name='{self.item_name}', quantity={self.quantity}, price={self.price}, status='{self.status}')>"


