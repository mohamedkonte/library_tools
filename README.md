# Free Community Library Tools

## Project Overview

Free Community Library Tools is a web application that allows
community members to browse, reserve, and borrow tools from
a community library.

## Team Information

- **Team:** MK Support
- **Members:** Blaise Amisi and Mohamed Konte
- **Course:** CS 2450 – Software Engineering
- **Semester:** Fall 2026

## Technologies Used

- Python 3.10+
- Flask
- HTML
- CSS
- Git and GitHub

## Features

- Member registration and login
- Tool catalog browsing
- Tool availability checking
- Member eligibility verification
- Booking cart management
- Tool reservation confirmation
- Borrowing duration validation (1–7 days)
- Welcome email functionality (optional SMTP configuration)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mohamedkonte/library_tools.git
cd library_tools
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows (Git Bash):

```bash
source .venv/Scripts/activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Generate a secure Flask secret key:

```bash
python -c "import secrets; print('FLASK_SECRET_KEY=' + secrets.token_hex(32))" > .env
```

The `.env` file stores sensitive configuration locally and
must not be committed to GitHub.

The `.env.example` file provides a configuration reference.

SMTP configuration is optional for the prototype.

### Environment Configuration

Create a `.env` file in the project root using `.env.example` as a template.

Generate a secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Configure the following environment variables:

```env
FLASK_SECRET_KEY=<your-generated-secret-key>
DEMO_ALICE_PASSWORD=<choose-a-password>
DEMO_BOB_PASSWORD=<choose-a-password>
```

The application provides two demonstration accounts:

| Email | Account Status |
|---|---|
| alice@example.com | Eligible to borrow |
| bob@example.com | Suspended |

Use the passwords configured in your local `.env` file to log in.

Passwords are hashed using Werkzeug before being stored.
The `.env` file is excluded from version control to protect credentials.

### 6. Run the application

From the project root, run:

```bash
python -m web_ui.app
```

### 7. Open the application

Open your browser and navigate to:

http://127.0.0.1:5000

To stop the application, press Ctrl + C in the terminal.

## Project Structure

```text
library_tools/
├── account/
│   └── member_account.py
├── catalog/
│   └── catalog.py
├── data/
│   ├── repository.py
│   └── email_service.py
├── reservation/
│   └── reservation.py
├── staff/
│   └── staff_service.py
├── web_ui/
│   └── app.py
├── static/
├── templates/
├── docs/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Architecture

The application follows a layered architecture and uses
the repository pattern.

- account: Member registration, authentication, and eligibility.
- catalog: Tool information and availability.
- data: Data storage and email integration.
- reservation: Reservation processing and borrowing rules.
- staff: Staff operations and future return functionality.
- web_ui: Web application routes and user interaction.

## Project Documentation

The docs/ folder contains the previous project deliverables:

- Assignment 1: Software Requirements Specification
- Assignment 2: UML Models
- Assignment 3: System Design

## Project Status

This application is a working prototype developed for
Assignment 4.

The core reservation use case is implemented, including
validation and exception handling.

The current prototype uses an in-memory repository.
Persistent database storage, automated due-date reminders,
staff return operations, and automatic overdue suspension
are planned for future development.