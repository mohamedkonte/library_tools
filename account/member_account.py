from werkzeug.security import generate_password_hash, check_password_hash
class Member:
    def __init__(self, member_id: str, name: str, email: str, password: str, is_suspended: bool = False):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.password = generate_password_hash(password)
        self.is_suspended = is_suspended

    def isEligibleToBorrow(self) -> bool:
        return not self.is_suspended

    def suspendBorrowing(self) -> None:
        self.is_suspended = True

    def restoreBorrowing(self) -> None:
        self.is_suspended = False


class AccountService:
    def __init__(self, repository):
        self.repository = repository

    def authenticate(self, email: str, password: str) -> Member:
        member = self.repository.get_member_by_email(email)
        if not member or not check_password_hash(member.password, password):
            raise ValueError("Invalid email or password.")
        return member

    def register_member(self, name: str, email: str, password: str) -> Member:
        if not name.strip() or not email.strip() or not password.strip():
            raise ValueError("All fields are required.")
        if self.repository.get_member_by_email(email):
            raise ValueError("An account with this email already exists.")

        new_id = f"M{len(self.repository.members) + 1:03d}"
        new_member = Member(new_id, name.strip(), email.strip().lower(), password)
        self.repository.add_member(new_member)
        return new_member

    def verify_member_eligibility(self, member_id: str) -> Member:
        member = self.repository.get_member(member_id)
        if not member:
            raise ValueError(f"Member ID '{member_id}' was not found.")
        if not member.isEligibleToBorrow():
            raise PermissionError(
                f"Account suspended for {member.name}. Overdue tools must be returned before borrowing."
            )
        return member