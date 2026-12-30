from sqlalchemy import Column, Integer, String, Float
from database import Base


class Expense(Base):
    __tablename__ = "expenses"

    expense_id = Column(Integer, primary_key=True, index=True)
    payer = Column(String(50), nullable=False)
    amount = Column(Float, nullable=False)
    description = Column(String(100), nullable=False)   