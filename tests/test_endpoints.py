from app.endpoints import get_banks, search_branches
from app.db import SessionLocal


def test_get_banks_pagination():
    db = SessionLocal()
    try:
        data = get_banks(page=1, per_page=2, db=db)
        assert "banks" in data
        assert "total" in data
        assert "page" in data
        assert "per_page" in data
        assert isinstance(data["banks"], list)
    finally:
        db.close()


def test_search_pagination_returns_metadata():
    db = SessionLocal()
    try:
        data = search_branches(city="Mumbai", page=1, per_page=1, db=db)
        assert "items" in data
        assert "total" in data
        assert "page" in data
        assert "per_page" in data
        assert isinstance(data["items"], list)
    finally:
        db.close()


def test_search_filters():
    db = SessionLocal()
    try:
        data = search_branches(bank_name="HDFC", page=1, per_page=5, db=db)
        assert data["page"] == 1
        assert data["per_page"] == 5
        assert isinstance(data["items"], list)
    finally:
        db.close()