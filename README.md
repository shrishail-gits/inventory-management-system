# Inventory Management System

A Django + MySQL inventory management application with product management, stock movements, sales recording, low-stock alerts, dashboard metrics, and Django authentication.

## Features
- Login/logout using Django's built-in authentication
- Dashboard with product count, stock units, inventory value, and low-stock count
- Product CRUD: create, view, edit, delete, search
- Stock-in and stock-out records
- Sales recording with automatic stock deduction
- Transaction history
- Low-stock indicator
- Django admin

## Requirements
- Python 3.10+
- MySQL 8+
- Git (optional)

## Setup (Windows PowerShell)

1. Open this folder in VS Code.
2. Create and activate a virtual environment:

   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

4. Create a MySQL database:

   ```sql
   CREATE DATABASE inventory_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

5. Copy `.env.example` to `.env`, then set your MySQL username and password.

   PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

6. Run migrations and create an admin account:

   ```powershell
   python manage.py migrate
   python manage.py createsuperuser
   ```

7. Start the development server:

   ```powershell
   python manage.py runserver
   ```

8. Open http://127.0.0.1:8000/ and sign in with the superuser credentials.

## Notes
- The app is configured for MySQL. Make sure the MySQL server is running before migrations.
- The `.env` file is intentionally excluded from Git. Never commit database passwords or secret keys.
- This is a development starter. Before public deployment, set `DEBUG=False`, use a strong secret key, configure `ALLOWED_HOSTS`, HTTPS, static-file serving, and production database credentials.
