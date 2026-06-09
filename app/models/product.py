from sqlalchemy import Column, Integer, String, Float
from app.models.base import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255))
    sku = Column(String(100), unique=True, index=True)
    price = Column(Float)
    current_stock = Column(Integer, default=0)
    min_stock_level = Column(Integer, default=5)