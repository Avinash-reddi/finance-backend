from fastapi import FastAPI
from .database import Base, engine
from .routes import transactions, analytics

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(transactions.router, prefix="/transactions")
app.include_router(analytics.router, prefix="/analytics")