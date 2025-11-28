from pydantic import BaseModel
from typing import List


class BranchOut(BaseModel):
    ifsc: str
    bank_id: str
    branch: str
    address: str
    city: str
    district: str
    state: str
    bank_name: str

    class Config:
        orm_mode = True


class PaginatedBranches(BaseModel):
    items: List[BranchOut]
    total: int
    page: int
    per_page: int


class PaginatedBanks(BaseModel):
    banks: List[str]
    total: int
    page: int
    per_page: int


class BankListOut(PaginatedBanks):
    pass
