# Tavul Trader SIMS

Smart Inventory Management System (SIMS) for IT0303 Object Oriented Programming and Design.

## Overview
SIMS is a Flask-based inventory management application built with Python, Flask, SQLAlchemy, and MySQL. It demonstrates MVC architecture, OOP design, role-based access control, and reporting features.

## Features
- User authentication with login, logout, and secure password hashing
- Admin and Staff user roles
- Product CRUD and reorder level alerts
- Supplier and category management
- Order creation with automatic stock update
- Dashboard reporting and low-stock notifications
- Admin user management and password reset
- Documentation and developer information pages

## Setup
1. Copy `.env.example` to `.env` and update values.
2. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
3. Create the MySQL database according to `DATABASE_URL` in `.env`.
4. Initialize the application and create tables:
   ```powershell
   python
   >>> from app import create_app, db
   >>> app = create_app()
   >>> with app.app_context():
   ...     db.create_all()
   ...
   ```
5. Seed default users and lookup data by running the app once or using Flask shell.

## Run
```powershell
python app.py
```
Then open `http://localhost:5000`.

## Default Users
- Admin: `admin` / `Pass@2026!`
- Basic: `basic` / `Pass@2026!`

## PHPMyAdmin
Recommended credentials for local MySQL / phpMyAdmin:
- Username: `root`
- Password: (none)

## Deployment Script
Run the deployment helper:
```powershell
.\run.ps1
```

## Notes
- The application is organized with Flask Blueprints in `app/routes`.
- Models are defined in `app/models.py` and follow SOLID design principles.
- Templates are stored in `app/templates`, with separate folders for auth, main, and admin modules.
- A documentation PDF is available at `app/static/docs/documentation.pdf`.
