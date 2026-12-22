
# EyeROV Equipment Tracker

A full-stack equipment inventory management application built using Python Flask, SQLite, HTML, CSS, JavaScript and Flask-SocketIO.

## Features

- Login-protected dashboard
- Add, view, edit and delete equipment
- Equipment types and status management
- REST API with input validation
- Real-time inventory synchronization across multiple browser tabs using WebSockets
- SQLite database for persistent storage
- Dockerfile and Docker Compose configuration

## Technology Stack

- Backend: Python, Flask
- Frontend: HTML, CSS, JavaScript
- Database: SQLite, Flask-SQLAlchemy
- Real-time communication: Flask-SocketIO
- Authentication: Flask-Login
- Containerization: Docker

## Requirements

- Python 3.10 or later
- pip

## Run Locally

Clone the repository:

```bash
git clone https://github.com/ranjana-git123/eyerov-equipment-tracker.git
cd eyerov-equipment-tracker
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables in PowerShell:

```powershell
$env:SECRET_KEY = "your-own-random-secret"
$env:ADMIN_USERNAME = "admin"
$env:ADMIN_PASSWORD = "your-own-strong-password"
```

Start the application:

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

**Important:** Set ADMIN_PASSWORD before the first run when creating a new database. Existing admin accounts are preserved on subsequent runs.

## API Endpoints

All equipment API endpoints require an authenticated session.

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/equipment | List equipment |
| POST | /api/equipment | Add equipment |
| PUT | /api/equipment/<id> | Update equipment |
| DELETE | /api/equipment/<id> | Delete equipment |

Example JSON request:

```json
{
  "name": "Underwater Robot",
  "type": "Robotics",
  "status": "Available"
}
```

Allowed statuses:

- Available
- In Use
- Maintenance

## Real-Time Synchronization

When equipment is added, updated or deleted, the server broadcasts an equipment_changed Socket.IO event.

All connected dashboards automatically refresh their inventory without requiring a manual page refresh.

## Docker

The project includes a Dockerfile and Docker Compose configuration.

Configure the required environment variables before starting the Docker application. See the Docker Compose configuration for details.

## Security Notes

- Passwords are stored as secure password hashes.
- Secret keys and initial admin credentials are supplied through environment variables.
- Do not publish real passwords, secret keys or database files.

## Author

Ranjana Devi K.

GitHub: https://github.com/ranjana-git123
