import os
from dotenv import load_dotenv
load_dotenv()

from typing import List, Optional
from datetime import datetime, timezone
from sqlalchemy import create_engine, Column, Integer, String, Numeric, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.pool import QueuePool

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/postgres")

# PostgreSQL connection pooling setup
engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Portfolio(Base):
    __tablename__ = "portfolio"

    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String(20), unique=True, nullable=False)
    quantidade = Column(Numeric(12, 4), nullable=False)
    preco_medio = Column(Numeric(12, 2), nullable=False)
    peso_alvo = Column(Numeric(5, 2), nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

def init_db():
    """Initializes the database by creating all tables defined in Base."""
    Base.metadata.create_all(bind=engine)

def get_db():
    """Yields a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CRUD Helpers
def get_portfolio_item(db, ticker: str) -> Optional[Portfolio]:
    return db.query(Portfolio).filter(Portfolio.ticker == ticker).first()

def get_all_portfolio_items(db) -> List[Portfolio]:
    return db.query(Portfolio).all()

def create_portfolio_item(db, ticker: str, quantidade: float, preco_medio: float, peso_alvo: float) -> Portfolio:
    item = Portfolio(
        ticker=ticker,
        quantidade=quantidade,
        preco_medio=preco_medio,
        peso_alvo=peso_alvo
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def update_portfolio_item(db, ticker: str, nova_quantidade: float, novo_peso_alvo: float) -> Optional[Portfolio]:
    item = get_portfolio_item(db, ticker)
    if item:
        item.quantidade = nova_quantidade
        item.peso_alvo = novo_peso_alvo
        db.commit()
        db.refresh(item)
    return item

def delete_portfolio_item(db, ticker: str) -> bool:
    item = get_portfolio_item(db, ticker)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False
