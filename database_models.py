from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Product(Base):

    __tablename__ = "product"

    id=Column(Integer, index=True, primary_key=True)
    name=Column(String)
    price=Column(Float)
    quantity=Column(Integer)
    description=Column(String)
