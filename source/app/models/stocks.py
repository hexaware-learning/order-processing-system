import logging
from app.db import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import types
from datetime import datetime
from sqlalchemy.engine.base import Connection
from sqlalchemy.orm.mapper import Mapper


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class Stock(Base):
    """ Represents stocks table in database """

    __tablename__ = "stocks"

    id: Mapped[int] = mapped_column(types.Integer, primary_key=True, index=True)
    
    