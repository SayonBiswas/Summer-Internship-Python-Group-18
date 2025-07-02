# 📚 Silicon Campus Hub – A Student Community Portal

A simple and modular student community platform built using **FastAPI**. CampusHub connects students and admins with features like announcements, login/registration, and a lost & found system.

---

## 🚀 Core Features / Modules

| Module              | Purpose                                                                    |
|---------------------|----------------------------------------------------------------------------|
| 👥 User Management   | Register/login functionality and role-based access (Reader/Admin)          |
| 📢 Announcements     | Admins can post announcements; reader can view them                        |
| 🧳 Lost & Found      | Students can report or search for lost/found items, optionally with images |

---

## 🌐 RESTful API Endpoints

### 👥 User Management

| Endpoint     | Method | Purpose                                      |
|--------------|--------|----------------------------------------------|
| `/register`  | POST   | Register a new user                          |
| `/login`     | POST   | Login and receive auth token/session         |
| `/logout`    | GET    | Logout the current user                      |

### 📢 Announcements

| Endpoint                            | Method | Purpose                                                     |
|------------------------------------|--------|-------------------------------------------------------------|
| `/announcements`                   | GET    | Get list of announcements                                   |
| `/admin/announcements`            | POST   | Post a new announcement (admin)                             |
| `/admin/announcements/<id>` | GET    | Get a specific announcement (student has to implement this) |
| `/admin/announcements/<id>/delete` | DELETE | Delete an announcement (admin)                              |

### 🧳 Lost & Found

🚧 **Note**: To be implemented by you! Use the login and announcement services as examples.

| Endpoint                     | Method  | Purpose                                 |
|-----------------------------|---------|-----------------------------------------|
| `/lost-found`               | GET     | Get all lost/found items                |
| `/lost-found/<id>`          | GET     | Get a specific lost/found item          |
| `/lost-found`               | POST    | Create a new lost/found entry           |
| `admin/lost-found/<id>/delete`   | DELETE  | Delete a lost/found item (admin) |

---

## 🧑‍💻 Tasks for You

1. ✅ **Understand the existing login and announcement modules.**
2. ✅ **Install SQLite Viewer (see below).**
3. 🚧 **Implement the Lost & Found service** just like announcement service.
4. 🚧 **Write a password strength validator:**

```python
def validate_password_strength(password: str) -> bool:
    """
    Checks for at least:
    - 8 characters
    - 1 uppercase
    - 1 lowercase
    - 1 digit
    - 1 special character
    """
   pass
```

## 🚀 Running the Project

### 🧾 Prerequisites

- Python **3.9+**
- VSCode with **SQLite Viewer** (for DB browsing)

---

### 🔌 Install SQLite Viewer in VSCode

1. Open VSCode
2. Press `Ctrl+Shift+X` to open Extensions
3. Search for **SQLite Viewer**
4. Click **Install**
5. Use Explorer to open `campus.db` and inspect tables/data

---

### 📦 Installation

```bash
# Clone the project
git clone https://github.com/Syllogistek-System/silicon-campus-hub-team-<id>.git
cd silicon-campus-hub-team-<id>

# Create a virtual environment
python -m venv venv
source venv/bin/activate       # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## ▶️ Run the Project

```bash
uvicorn app.main:app --reload
```

## 🌐 Test your APIs using Swagger UI

Open your browser and navigate to:

http://127.0.0.1:8000/docs

This opens the **Swagger UI** where you can test all available API endpoints interactively.

---

### 🔐 Authentication in Swagger

1. Click the **"Authorize"** button at the top right of the Swagger UI.
2. In the dialog box, enter your JWT token like this:
3. Click **Authorize** and then **Close**.

> 💡 You can obtain the token by sending a POST request to the `/login` endpoint with valid credentials.
