import unittest
from unittest.mock import patch

from account.member_account import AccountService
from data.repository import LibraryRepository


class TestAccountService(unittest.TestCase):

    def setUp(self):
        with patch.dict("os.environ", {
            "DEMO_ALICE_PASSWORD": "TestAlice123",
            "DEMO_BOB_PASSWORD": "TestBob123"
        }):
            self.repository = LibraryRepository()

        self.account_service = AccountService(self.repository)

    # UT-01: Valid login credentials
    def test_valid_authentication(self):
        member = self.account_service.authenticate(
            "alice@example.com", "TestAlice123"
        )

        self.assertEqual(member.member_id, "M001")

    # UT-02: Invalid login credentials
    def test_invalid_authentication(self):
        with self.assertRaises(ValueError):
            self.account_service.authenticate(
                "alice@example.com", "WrongPassword"
            )

    # UT-03: Successful member registration
    def test_register_member(self):
        member = self.account_service.register_member(
            "Test Member",
            "test@example.com",
            "TestPassword123"
        )

        self.assertEqual(member.email, "test@example.com")
        self.assertEqual(
            self.repository.get_member(member.member_id),
            member
        )

    # UT-04: Suspended member eligibility
    def test_suspended_member(self):
        with self.assertRaises(PermissionError):
            self.account_service.verify_member_eligibility("M002")


if __name__ == "__main__":
    unittest.main()