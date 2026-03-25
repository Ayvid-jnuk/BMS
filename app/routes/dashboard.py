from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app import models
from app.deps import get_db

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/")
def get_dashboard(db: Session = Depends(get_db)):
    total_sales = db.query(func.sum(models.Sale.total_price)).scalar() or 0
    total_items = db.query(func.sum(models.Sale.quantity)).scalar() or 0

    low_stock = db.query(models.Product).filter(models.Product.stock <= 5).all()

    return {
        "total_revenue": total_sales,
        "total_items_sold": total_items,
        "low_stock_products": [
            {"name": p.name, "stock": p.stock} for p in low_stock
        ]
    }