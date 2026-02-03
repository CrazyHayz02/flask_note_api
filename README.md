# Flask Notes App

A secure, full-stack Flask web application that allows users to register, log in, and create or delete personal notes.  
Built using best practices such as the app factory pattern, environment-based configuration, authentication, and RESTful APIs.

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project stricture](#project-structure)
- [Setup & Installation](#setup--installation)
- [API Endpoints](#api-endpoints)
- [Testing](#testing)
- [Authentication & Security](#authentication-&-security)

---

## 🚀 Features

- User registration and login
- Secure password hashing
- Session-based authentication (Flask-Login)
- Create and delete personal notes
- Authorisation checks (users can only access their own notes)
- REST API endpoints for notes
- Flash messages for login errors
- Clean, scalable project structure

---

## 🧱 Tech Stack

- **Backend:** Python, Flask  
- **Database:** SQLite (SQLAlchemy ORM)  
- **Authentication:** Flask-Login  
- **Configuration:** Environment variables (`python-dotenv`)  
- **Frontend:** HTML, Jinja2 templates  

---

## 📁 Project Structure

```text
flask-notes-app/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── routes.py
│   ├── auth.py
│   └── errors.py
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   └── notes.html
├── tests/
│   └── test_app.py
├── .env
├── requirements.txt
├── run.py
└── README.md
```

---

## ⚙️ Setup & Installation
### 1️⃣ Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate      # Windows
```

#### OR 
Click `notes.ps1` in the `flask-notes-app/`

```
./notes.ps1
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Configure environment variables

Create a `.env` file in the project root:

```bash
SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///notes.db
```

### 4️⃣ Run the application

```bash
python run.py
```

### 

The API will run at `http://127.0.0.1:5000/`

---

## 📚 API Endpoints

| Method | Endpoint    | Description       |
| ------ | ----------- | ----------------- |
| GET    | /notes      | List all notes    |
| GET    | /notes/<id> | Get note by ID    |
| POST   | /notes      | Create a new note |
| PUT    | /notes/<id> | Update a note     |
| DELETE | /notes/<id> | Delete a note     |

---

## 🔐 Authentication & Security
- Passwords are hashed using Werkzeug
- Login errors use generic messages to prevent user enumeration
- Protected routes require authentication
- Users can only access and delete their own notes

---

## 📝 Application Flow

1. A user registers an account using a username and password.
2. The user logs in with valid credentials.
3. After authentication, the user is granted access to protected routes.
4. An authenticated user can:
   - Create new notes
   - View a list of their existing notes
   - Delete their own notes
5. Each note is associated with the authenticated user.
6. Authorisation checks ensure users can only access or delete notes they own.
7. Unauthenticated users are redirected to the login page or blocked from API access.

