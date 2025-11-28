from sqlalchemy import Column, String
from .db import Base


class BankBranch(Base):
    __tablename__ = "bank_branches"

    ifsc = Column(String, primary_key=True)
    bank_id = Column(String)
    branch = Column(String)
    address = Column(String)
    city = Column(String)
    district = Column(String)
    state = Column(String)
    bank_name = Column(String)
