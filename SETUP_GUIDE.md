# TAVUL TRADER SIMS - SETUP & TROUBLESHOOTING GUIDE

## Quick Start (Windows)

### Option 1: Using the Startup Script (Recommended)
1. Double-click `START_APP.bat`
2. Wait for dependencies to install (may take 1-2 minutes)
3. When you see `Running on http://127.0.0.1:5000`, open your browser to:
   ```
   http://localhost:5000/login
   ```
4. Login with:
   - **Username:** admin
   - **Password:** Pass@2026!

### Option 2: Manual Setup (Command Prompt)
1. Open Command Prompt (NOT PowerShell)
2. Navigate to the app directory:
   ```cmd
   cd "c:\Users\LIANNE TAVUL\OneDrive - Institute of Business Studies\Attachments\Pictures\Tavul Trader SIMS"
   ```
3. Install dependencies:
   ```cmd
   pip install -r requirements.txt
   ```
4. Start the Flask app:
   ```cmd
   python app.py
   ```
5. Open browser to: `http://localhost:5000/login`

---

## Debugging & Troubleshooting

### Issue 1: "Python not found" or "pip not found"
**Solution:**
- Install Python 3.7+ from https://www.python.org/
- Make sure to check "Add Python to PATH" during installation
- Restart Command Prompt after installation

### Issue 2: "ERR_CONNECTION_REFUSED"
**This means the Flask server is not running.**

**Solutions:**
1. Make sure Command Prompt window with the app is still open and showing "Running on http://127.0.0.1:5000"
2. The app didn't start successfully - check for errors in the Command Prompt
3. Port 5000 is already in use - see Issue 4 below

### Issue 3: "ModuleNotFoundError" or "No module named 'flask'"
**Solution:**
- The dependencies didn't install correctly
- Run: `pip install -r requirements.txt`
- If that fails, try: `pip install --upgrade pip`
- Then try installing dependencies again

### Issue 4: "Address already in use" or "Port 5000 is in use"
**Solution:**
1. Close the previous Flask instance (close the Command Prompt window running the app)
2. Wait a few seconds
3. Try starting again

Alternatively, to use a different port:
```cmd
python -c "from app import create_app; app = create_app(); app.run(port=5001)"
```
Then visit: `http://localhost:5001/login`

### Issue 5: "Database is locked"
**Solution:**
1. Close the Flask app
2. Delete the `inventory.db` file
3. Start the app again - it will create a fresh database

### Issue 6: Cannot login even with correct credentials
**Solution:**
1. Make sure you're using the default credentials:
   - Username: **admin**
   - Password: **Pass@2026!**
2. If you changed the credentials, reset the database by deleting `inventory.db` and restarting

---

## Debugging the App

### Run the Debug Script
If you want to check everything before starting the app:
```cmd
python debug_app.py
```
This will check:
- Python version
- All dependencies are installed
- Configuration is correct
- Database connection works
- Routes are registered

### Check Logs
When the Flask app is running, watch the Command Prompt window for error messages. Common issues appear as:
- Syntax errors in Python files
- Missing dependencies
- Database connection errors
- Template rendering errors

---

## Features

Once logged in, you can:
- **Dashboard**: View inventory overview and recent orders
- **Products**: Add, edit, delete, and manage products
- **Orders**: Create and manage customer orders
- **Suppliers**: Manage supplier information
- **Categories**: Manage product categories
- **Customers**: Manage customer data
- **Admin Features** (admin login only):
  - **Reports**: View comprehensive analytics and reports
  - **User Management**: Create and manage system users

---

## Default Accounts

| Username | Password    | Role  |
|----------|------------|-------|
| admin    | Pass@2026! | Admin |
| basic    | Pass@2026! | Staff |

---

## File Structure

```
Tavul Trader SIMS/
├── app.py                 # Flask app entry point
├── config.py             # Configuration settings
├── .env                  # Environment variables (created on first run)
├── requirements.txt      # Python dependencies
├── START_APP.bat        # Windows startup script
├── debug_app.py         # Debugging script
├── inventory.db         # SQLite database (created on first run)
│
├── app/
│   ├── __init__.py      # App factory
│   ├── models.py        # Database models
│   ├── forms.py         # WTForms definitions
│   ├── routes/          # Blueprint route handlers
│   │   ├── auth.py     # Login/Register
│   │   ├── main.py     # Main features
│   │   └── admin.py    # Admin features
│   ├── static/          # CSS, JS, images
│   └── templates/       # HTML templates
│
└── tests/               # Test files
```

---

## Technology Stack

- **Framework**: Flask 2.3.3
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: Flask-Login
- **Forms**: Flask-WTF with WTForms
- **Database Migration**: Flask-Migrate

---

## Support

If you encounter issues:
1. Run `python debug_app.py` to check system status
2. Check the Command Prompt window for error messages
3. Review the "Troubleshooting" section above
4. Make sure all dependencies are installed: `pip install -r requirements.txt`

---

## Notes

- The app runs in **Debug Mode** by default (development mode)
- The database is **SQLite** (file-based, no server needed)
- The app creates default data on first run
- Change the SECRET_KEY in `.env` for production use
- All user passwords are hashed using Werkzeug security

---

Last updated: 2026-05-17
