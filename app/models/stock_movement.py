from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime
from app.models.base import Base


class StockMovement(Base):
    __tablename__ = "stock_movements"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    type = Column(String(10))  # IN / OUT
    quantity = Column(Integer)
    reason = Column(String(255))
    created_by = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)