# Free Community Library Tools

## Project Overview

Free Community Library Tools is a web application that allows community members to browse, reserve, and borrow tools from a community library.

## Team Information

- **Team:** MK Support
- **Members:** Blaise Amisi and Mohamed Konte
- **Course:** CS 2450 – Software Engineering
- **Semester:** Fall 2026

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Git and GitHub

## Features

- Member registration and login
- Tool catalog browsing
- Tool availability checking
- Booking cart management
- Tool reservation confirmation
- Borrowing duration validation
- Welcome email functionality (requires SMTP configuration)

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

Generate a secure Flask secret key by running:

```bash
python -c "import secrets; print('FLASK_SECRET_KEY=' + secrets.token_hex(32))" > .env
```

The `.env` file stores sensitive configuration locally and must not be committed to GitHub. The `.env.example` file is provided as a configuration reference.

SMTP configuration is optional for the prototype.

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Open your web browser and navigate to:

```text
http://127.0.0.1:5000
```

To stop the application, press `Ctrl + C` in the terminal.
```

## Project Structure

```text
library_tools/
├── docs/
├── static/
├── templates/
├── .gitignore
├── app.py
├── catalog.py
├── email_service.py
├── member_account.py
├── repository.py
├── reservation.py
├── staff_service.py
├── requirements.txt
└── README.md
```

## Project Documentation

The `docs/` folder contains the previous project deliverables:

- Assignment 1: Software Requirements Specification
- Assignment 2: UML Models
- Assignment 3: System Design

## Project Status

This application is a working prototype developed for Assignment 4. Additional functionality and testing will be completed in future development stages.