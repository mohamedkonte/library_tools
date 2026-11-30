from datetime import datetime, timedelta


class Reservation:
    def __init__(self, reservation_id: str, member_id: str, tool_id: str, borrow_date: datetime, days: int = 7):
        self.reservation_id = reservation_id
        self.member_id = member_id
        self.tool_id = tool_id
        self.borrow_date = borrow_date
        self.days = days
        self.status = "PENDING"
        self.due_date = self.validateDuedate(borrow_date, days)

    def validateDuedate(self, borrow_date: datetime, days: int) -> datetime:
        if not (1 <= days <= 7):
            raise ValueError("Borrow duration must be between 1 and 7 days.")
        return borrow_date + timedelta(days=days)

    def confirm(self) -> None:
        self.status = "CONFIRMED"

    def markReturned(self) -> None:
        self.status = "RETURNED"


class ReturnRecord:
    """Stub for future Return Tool use case."""
    pass


class EmailReminder:
    """Stub for future automated due-date notifications."""
    pass


class ReservationService:
    def __init__(self, account_service, catalog_service, repository):
        self.account_service = account_service
        self.catalog_service = catalog_service
        self.repository = repository

    def borrow_tool(self, member_id: str, tool_id: str, days: int = 7) -> Reservation:
        if not (1 <= days <= 7):
            raise ValueError("Please select a borrow duration between 1 and 7 days.")

        member = self.account_service.verify_member_eligibility(member_id)
        tool = self.catalog_service.get_available_tool(tool_id)

        reservation_id = f"RES-{len(self.repository.reservations) + 1:03d}"
        reservation = Reservation(
            reservation_id=reservation_id,
            member_id=member.member_id,
            tool_id=tool.tool_id,
            borrow_date=datetime.now(),
            days=days,
        )
        reservation.confirm()
        tool.markReserved()
        self.repository.save_reservation(reservation)
        return reservation