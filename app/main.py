from fastapi import FastAPI
from app.database import Base, engine
from app.routes import auth, products, sales, dashboard

app = FastAPI(title="Inventory SaaS")

# Create DB tables
Base.metadata.create_all(bind=engine)

# Register routes
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(sales.router)
app.include_router(dashboard.router)


@app.get("/")
def root():
    return {"message": "Inventory SaaS Backend Running "}