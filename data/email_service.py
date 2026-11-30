import os
import smtplib
from email.message import EmailMessage


class EmailService:
    """Sends automated account notifications via SMTP (with safe console fallback for local testing)."""

    def __init__(self):
        self.smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.smtp_user = os.getenv("SMTP_USER", "")
        self.smtp_password = os.getenv("SMTP_PASSWORD", "")

    def send_welcome_email(self, recipient_email: str, member_name: str) -> bool:
        subject = "Welcome to Free Community Library Tools!"
        body = (
            f"Hi {member_name},\n\n"
            "You've created an account for Free Library Tools!\n\n"
            "You can now log in, browse available tools, and reserve items for free for up to 7 days.\n\n"
            "Best regards,\n"
            "Cedar City Free Community Library Tools Team"
        )

        # Fallback if SMTP credentials are not configured in .env
        if not self.smtp_user or not self.smtp_password:
            print(f"\n[EMAIL SIMULATION] To: {recipient_email} | Subject: {subject}\n{body}\n")
            return False

        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = self.smtp_user
        msg["To"] = recipient_email
        msg.set_content(body)

        try:
            with smtplib.SMTP(self.smtp_host, self.smtp_port, timeout=10) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_password)
                server.send_message(msg)
            return True
        except Exception as exc:
            print(f"[EMAIL ERROR] Could not send email to {recipient_email}: {exc}")
            return False