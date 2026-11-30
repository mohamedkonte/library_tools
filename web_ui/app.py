from dotenv import load_dotenv
import os
import sys
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, session, flash

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from data.repository import LibraryRepository
from account.member_account import AccountService
from catalog.catalog import ToolCatalogService
from reservation.reservation import ReservationService
from data.email_service import EmailService

load_dotenv(ROOT_DIR / ".env")

app = Flask(
    __name__,
    template_folder=str(ROOT_DIR / "templates"),
    static_folder=str(ROOT_DIR / "static"),
)

app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError(
        "FLASK_SECRET_KEY is missing. Please configure your .env file."
    )

# Wire components together
repo = LibraryRepository()
account_service = AccountService(repo)
catalog_service = ToolCatalogService(repo)
reservation_service = ReservationService(account_service, catalog_service, repo)
email_service = EmailService()


def get_current_member():
    member_id = session.get("member_id")
    if member_id:
        return repo.get_member(member_id)
    return None


def get_cart():
    return session.setdefault("cart", [])


@app.context_processor
def inject_cart_count():
    return {"cart_count": len(get_cart())}


@app.route("/")
def home():
    current_member = get_current_member()
    return render_template("home.html", current_member=current_member)


@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email", "")
    password = request.form.get("password", "")
    try:
        member = account_service.authenticate(email, password)
        session["member_id"] = member.member_id
        flash(f"Welcome back, {member.name}!", "success")
        return redirect(url_for("tools_page"))
    except ValueError as exc:
        flash(str(exc), "error")
        return redirect(url_for("home"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "")
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        try:
            member = account_service.register_member(name, email, password)
            session["member_id"] = member.member_id
            sent = email_service.send_welcome_email(member.email, member.name)
            if sent:
                flash(
                    f"Account created! Welcome, {member.name}. A confirmation email was sent to {member.email}.",
                    "success",
                )
            else:
                flash(
                    f"Account created! Welcome, {member.name}. (Configure SMTP in .env to send live emails.)",
                    "success",
                )
            return redirect(url_for("tools_page"))
        except ValueError as exc:
            flash(str(exc), "error")

    return render_template("register.html", current_member=get_current_member())


@app.route("/logout")
def logout():
    session.pop("member_id", None)
    session.pop("cart", None)
    flash("You have been logged out.", "success")
    return redirect(url_for("home"))


@app.route("/tools", methods=["GET", "POST"])
def tools_page():
    current_member = get_current_member()
    message = None
    error = None

    if request.method == "POST":
        if not current_member:
            flash("You must log in or create an account before booking a tool.", "error")
            return redirect(url_for("home"))

        tool_id = request.form.get("tool_id", "")
        try:
            days = int(request.form.get("days", 7))
            reservation = reservation_service.borrow_tool(current_member.member_id, tool_id, days)
            message = (
                f"Success! Reservation {reservation.reservation_id} confirmed for {days} day(s). "
                f"Due back on {reservation.due_date.strftime('%Y-%m-%d')}."
            )
        except (ValueError, PermissionError, RuntimeError) as exc:
            error = str(exc)

    return render_template(
        "tools.html",
        current_member=current_member,
        tools=catalog_service.list_tools(),
        reservations=repo.reservations,
        cart_count=len(get_cart()),
        message=message,
        error=error,
    )


@app.route("/cart")
def view_cart():
    current_member = get_current_member()
    cart_items = []
    for item in get_cart():
        tool = repo.get_tool(item["tool_id"])
        if tool:
            cart_items.append({
                "tool": tool,
                "days": item["days"],
                "still_available": tool.isAvailable(),
            })

    return render_template(
        "cart.html",
        current_member=current_member,
        cart_items=cart_items,
        reservations=repo.reservations,
    )

@app.route("/cart/add", methods=["POST"])
def add_to_cart():
    current_member = get_current_member()
    if not current_member:
        flash("You must log in or create an account before adding tools to your cart.", "error")
        return redirect(url_for("home"))

    tool_id = request.form.get("tool_id", "")
    try:
        account_service.verify_member_eligibility(current_member.member_id)

        days = int(request.form.get("days", 7))
        if not (1 <= days <= 7):
            raise ValueError("Borrow duration must be between 1 and 7 days.")

        tool = catalog_service.get_available_tool(tool_id)
        cart = get_cart()

        for entry in cart:
            if entry["tool_id"] == tool.tool_id:
                entry["days"] = days
                session.modified = True
                flash(f"Updated {tool.name} duration to {days} day(s) in your cart.", "success")
                return redirect(url_for("view_cart"))

        cart.append({"tool_id": tool.tool_id, "days": days})
        session.modified = True
        flash(f"Added {tool.name} ({days} day(s)) to your booking cart.", "success")
    except (ValueError, PermissionError, RuntimeError) as exc:
        flash(str(exc), "error")

    return redirect(url_for("tools_page"))


@app.route("/cart/remove/<tool_id>", methods=["POST"])
def remove_from_cart(tool_id):
    cart = get_cart()
    session["cart"] = [entry for entry in cart if entry["tool_id"] != tool_id.strip().upper()]
    session.modified = True
    flash("Removed tool from your booking cart.", "success")
    return redirect(url_for("view_cart"))


@app.route("/cart/checkout", methods=["POST"])
def checkout_cart():
    current_member = get_current_member()
    if not current_member:
        flash("Please log in to confirm your reservations.", "error")
        return redirect(url_for("home"))

    cart = get_cart()
    if not cart:
        flash("Your booking cart is empty.", "error")
        return redirect(url_for("view_cart"))

    confirmed = []
    errors = []
    remaining_cart = []

    for entry in cart:
        try:
            res = reservation_service.borrow_tool(
                current_member.member_id,
                entry["tool_id"],
                entry["days"],
            )
            confirmed.append(res)
        except (ValueError, PermissionError, RuntimeError) as exc:
            errors.append(f"{entry['tool_id']}: {exc}")
            remaining_cart.append(entry)

    session["cart"] = remaining_cart
    session.modified = True

    if confirmed:
        flash(f"Confirmed {len(confirmed)} tool reservation(s)!", "success")
    if errors:
        flash("Some items could not be reserved: " + "; ".join(errors), "error")

    return redirect(url_for("view_cart"))


if __name__ == "__main__":
    app.run(debug=True)