from sqlalchemy import Column, String, Integer
from database import Base

class MenuBooks(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, index= True, autoincrement= True)
    title = Column(String(100), nullable= False)
    author = Column(String(100), nullable= False)
    category = Column(String(100), nullable=False)