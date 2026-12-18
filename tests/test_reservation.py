import unittest
from unittest.mock import patch
from datetime import datetime, timedelta

from account.member_account import AccountService
from catalog.catalog import ToolCatalogService
from reservation.reservation import Reservation, ReservationService
from data.repository import LibraryRepository


class TestReservationService(unittest.TestCase):

    def setUp(self):
        with patch.dict("os.environ", {
            "DEMO_ALICE_PASSWORD": "TestAlice123",
            "DEMO_BOB_PASSWORD": "TestBob123"
        }):
            self.repository = LibraryRepository()

        self.account_service = AccountService(self.repository)
        self.catalog_service = ToolCatalogService(self.repository)

        self.reservation_service = ReservationService(
            self.account_service,
            self.catalog_service,
            self.repository
        )

    # UT-07: Successful reservation
    def test_successful_reservation(self):
        reservation = self.reservation_service.borrow_tool(
            "M001", "T101", 3
        )

        self.assertEqual(reservation.status, "CONFIRMED")
        self.assertEqual(reservation.member_id, "M001")
        self.assertEqual(reservation.tool_id, "T101")
        self.assertFalse(self.repository.get_tool("T101").isAvailable())
        self.assertIn(reservation, self.repository.reservations)

    # UT-08: Invalid borrowing duration
    def test_invalid_borrow_duration(self):
        for days in [0, 8]:
            with self.subTest(days=days):
                with self.assertRaises(ValueError):
                    self.reservation_service.borrow_tool(
                        "M001", "T101", days
                    )

    # UT-09: Prevent duplicate tool reservations
    def test_duplicate_reservation(self):
        self.reservation_service.borrow_tool("M001", "T101", 3)

        with self.assertRaises(RuntimeError):
            self.reservation_service.borrow_tool("M001", "T101", 3)

        self.assertEqual(len(self.repository.reservations), 1)

    # UT-10: Correct reservation due date
    def test_correct_due_date(self):
        borrow_date = datetime(2026, 12, 18)

        for days in [1, 7]:
            with self.subTest(days=days):
                reservation = Reservation(
                    "RES-001", "M001", "T101", borrow_date, days
                )

                self.assertEqual(
                    reservation.due_date,
                    borrow_date + timedelta(days=days)
                )


if __name__ == "__main__":
    unittest.main()