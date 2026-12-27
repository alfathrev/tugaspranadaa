import pytest

from app.agent.guardrails import evaluate_booking_guardrail
from app.services import library_service
from tests.test_library_service import temp_db  # noqa: F401


def stock(db):
    return library_service.search_books("BK-001", db_path=db)[0]["available_copies"]


def test_return_book_restores_stock_once(temp_db):
    before = stock(temp_db)
    loan = library_service.borrow_book("2301001", "BK-001", db_path=temp_db)
    library_service.return_book("2301001", loan["loan_id"], db_path=temp_db)
    again = library_service.return_book("2301001", loan["loan_id"], db_path=temp_db)
    assert again["idempotent_replay"] is True
    assert stock(temp_db) == before
    new = library_service.borrow_book("2301001", "BK-001", db_path=temp_db)
    assert new["loan_id"] != loan["loan_id"]


def test_return_book_rejects_other_member(temp_db):
    loan = library_service.borrow_book("2301001", "BK-001", db_path=temp_db)
    with pytest.raises(library_service.BusinessRuleError):
        library_service.return_book("2301002", loan["loan_id"], db_path=temp_db)


@pytest.mark.parametrize("attendees,expected", [(8, False), (9, True)])
def test_attendee_guardrail(attendees, expected):
    member = {"fine_amount": 0}
    assert evaluate_booking_guardrail(member, 9, 11, attendees)[0] is expected
