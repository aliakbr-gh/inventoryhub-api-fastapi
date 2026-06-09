from fastapi import HTTPException
from app.models.product import Product
from app.models.stock_movement import StockMovement

def create_product(db, data):
    product = Product(**data)

    db.add(product)
    db.commit()
    db.refresh(product)

    return product

def get_products(db):
    return db.query(Product).all()

def add_stock(db, product_id: int, quantity: int, user_id: int):
    product = get_products(db, product_id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product.current_stock += quantity

    movement = StockMovement(
        product_id=product_id,
        type="IN",
        quantity=quantity,
        reason="stock added",
        created_by=user_id
    )

    db.add(movement)
    db.commit()
    db.refresh(product)

    return product

def remove_stock(db, product_id: int, quantity: int, user_id: int):
    product = get_products(db, product_id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.current_stock < quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    product.current_stock -= quantity

    movement = StockMovement(
        product_id=product_id,
        type="OUT",
        quantity=quantity,
        reason="stock removed",
        created_by=user_id
    )

    db.add(movement)
    db.commit()
    db.refresh(product)

    return product