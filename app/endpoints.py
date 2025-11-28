from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from .db import SessionLocal
from .models import BankBranch
from . import schemas

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@router.get("/banks", response_model=schemas.BankListOut)
def get_banks(page: int = 1, per_page: int = 20, db: Session = Depends(get_db)):
    """Return distinct bank names with pagination and metadata."""
    max_per_page = 100
    if page < 1:
        page = 1
    if per_page < 1:
        per_page = 1
    if per_page > max_per_page:
        per_page = max_per_page

    offset = (page - 1) * per_page

    total = db.query(func.count(func.distinct(BankBranch.bank_name))).scalar() or 0

    result = (
        db.query(BankBranch.bank_name)
        .distinct()
        .offset(offset)
        .limit(per_page)
        .all()
    )
    banks = [row[0] for row in result]
    return {"banks": banks, "total": int(total), "page": page, "per_page": per_page}
@router.get("/branches/{ifsc}", response_model=schemas.BranchOut)
def get_branch(ifsc: str, db: Session = Depends(get_db)):
    return db.query(BankBranch).filter(BankBranch.ifsc == ifsc).first()
@router.get("/search", response_model=schemas.PaginatedBranches, tags=["search"])
def search_branches(
    city: Optional[str] = None,
    state: Optional[str] = None,
    branch: Optional[str] = None,
    bank_name: Optional[str] = None,
    page: int = 1,
    per_page: int = 20,
    db: Session = Depends(get_db),
):
    """Search branches by optional filters. Filters are case-insensitive and support partial matches.

    Pagination uses `page` (1-based) and `per_page` (max 100).
    """
    max_per_page = 100
    if page < 1:
        page = 1
    if per_page < 1:
        per_page = 1
    if per_page > max_per_page:
        per_page = max_per_page

    offset = (page - 1) * per_page

    query = db.query(BankBranch)

    if city:
        query = query.filter(BankBranch.city.ilike(f"%{city}%"))
    if state:
        query = query.filter(BankBranch.state.ilike(f"%{state}%"))
    if branch:
        query = query.filter(BankBranch.branch.ilike(f"%{branch}%"))
    if bank_name:
        query = query.filter(BankBranch.bank_name.ilike(f"%{bank_name}%"))

    total = query.count()

    results = query.offset(offset).limit(per_page).all()
    return {"items": results, "total": int(total), "page": page, "per_page": per_page}
