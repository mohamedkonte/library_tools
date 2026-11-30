import os
from account.member_account import Member
from catalog.catalog import Tool

class LibraryRepository:
    """In-memory repository preloaded with sample data for prototype testing."""

    def __init__(self):
        alice_password = os.getenv("DEMO_ALICE_PASSWORD")
        bob_password = os.getenv("DEMO_BOB_PASSWORD")

        if not alice_password or not bob_password:
            raise RuntimeError(
                "Demo account passwords are missing from the .env file."
            )

        self.members = {
            "M001": Member("M001", "Alice Johnson", "alice@example.com", alice_password, is_suspended=False),
            "M002": Member("M002", "Bob Smith", "bob@example.com", bob_password, is_suspended=True),
        }
        self.tools = {
            "T101": Tool("T101", "Estwing Axe", "Woodworking", available=True, image_url="images/ax2.png"),
            "T102": Tool("T102", "Uline Bend Cutter", "Hand Tools", available=True, image_url="images/Bend Cutter.png"),
            "T103": Tool("T103", "Milwaukee Blade Knife", "Hand Tools", available=True, image_url="images/blade knife.png"),
            "T104": Tool("T104", "Fiskars Digging Shovel", "Yard & Garden", available=False, image_url="images/Digging shovel.png"),
            "T105": Tool("T105", "Fiskars X7 Hatchet", "Woodworking", available=True, image_url="images/fiskars.png"),
            "T106": Tool("T106", "Ryobi Blower / Hand Vacuum", "Yard & Garden", available=True, image_url="images/hand vaccum.png"),
            "T107": Tool("T107", "Husky Utility Knife", "Hand Tools", available=True, image_url="images/haskty.png"),
            "T108": Tool("T108", "Household Tool Kit", "Hand Tools", available=True, image_url="images/Household.jpg"),
            "T109": Tool("T109", "Husky Folding Knife", "Hand Tools", available=True, image_url="images/husky small.png"),
            "T110": Tool("T110", "Milwaukee Angle Grinder", "Power Tools", available=True, image_url="images/milwauke.png"),
        }
        self.reservations = []

    def get_member(self, member_id: str):
        return self.members.get(member_id.strip().upper())

    def get_member_by_email(self, email: str):
        clean_email = email.strip().lower()
        for member in self.members.values():
            if member.email.lower() == clean_email:
                return member
        return None

    def add_member(self, member: Member):
        self.members[member.member_id] = member

    def get_tool(self, tool_id: str):
        return self.tools.get(tool_id.strip().upper())

    def save_reservation(self, reservation):
        self.reservations.append(reservation)