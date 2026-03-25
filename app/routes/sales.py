from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas
from app.deps import get_db
from app.utils.invoice import generate_invoice
from fastapi.responses import FileResponse

router = APIRouter(prefix="/sales", tags=["Sales"])

@router.post("/")
def create_sale(sale: schemas.SaleCreate, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == sale.product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.stock < sale.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock")

    total_price = product.price * sale.quantity

    # 🔥 LIVE STOCK UPDATE
    product.stock -= sale.quantity

    new_sale = models.Sale(
        product_id=sale.product_id,
        quantity=sale.quantity,
        total_price=total_price
    )

    db.add(new_sale)
    db.commit()

    invoice_path = generate_invoice(
        product.name,
        sale.quantity,
        product.price,
        total_price
    )

    return {
        "message": "Sale successful",
        "remaining_stock": product.stock,
        "invoice": invoice_path
    }