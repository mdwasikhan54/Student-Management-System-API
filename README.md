<div align="center">

# 🚀 Student Management System API
### *High-Performance Backend System with Authentication*

[![Python](https://img.shields.io/badge/Python-3.13%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Security](https://img.shields.io/badge/Security-Bcrypt%20Hashing-red?style=for-the-badge&logo=security&logoColor=white)](https://pypi.org/project/passlib/)

<br>

> A production-ready RESTful API architecture designed for educational institutions. Built with **FastAPI**, it demonstrates best practices in **secure authentication**, **data persistence**, and **scalable API design**.

[Key Features](#-key-features) • [Installation](#-installation--usage) • [API Reference](#-api-endpoints-reference) • [Roadmap](#-future-roadmap)

</div>

---

## 🌟 Key Features

This project serves as a comprehensive example of a modern backend system, highlighting the following capabilities:

### 👨‍🎓 Student Management Module (CRUD)
* **Create:** Register students with strict validation (Name, Age, Email).
* **Read:** Retrieve student lists with **Smart Pagination** and **Search** filters.
* **Update:** Partial updates (PATCH) ensuring data integrity.
* **Delete:** Secure removal of student records.
* **Localisation:** Supports multi-language responses (e.g., Bengali/English headers).

### 🔐 Authentication & Security
* **User Registration:** Secure sign-up flow with duplicate username detection.
* **Password Security:** Implements **Bcrypt** hashing algorithm to protect user credentials.
* **Scalable Auth:** Designed with a modular structure ready for **JWT (JSON Web Token)** integration.

### ⚙️ Technical Excellence
* **Custom Persistence Layer:** A lightweight JSON-based database engine mimicking real-world database operations.
* **Robust Validation:** Uses **Pydantic V2** for high-performance data validation.
* **Error Handling:** Centralised exception handling for clean API responses (400, 404, 500).

---

## 🛠️ Tech Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Core Language** | [Python 3.12+](https://www.python.org/) | The logic layer using modern Python features (Type Hinting). |
| **Framework** | [FastAPI](https://fastapi.tiangolo.com/) | High-performance async framework for API building. |
| **Server** | [Uvicorn](https://www.uvicorn.org/) | Lightning-fast ASGI server implementation. |
| **Validation** | [Pydantic](https://docs.pydantic.dev/) | Data validation and settings management using Python type hints. |
| **Security** | [Passlib (Bcrypt)](https://passlib.readthedocs.io/) | Library for secure password hashing. |
| **Database** | [JSON Storage (Python)](https://docs.python.org/3/library/json.html) | Custom file-based NoSQL-style storage system. |
---

## 🚀 Installation & Usage

Follow these steps to set up the project locally.

### 1. Prerequisites
Ensure you have **Python 3.10+** and **Git** installed on your machine.

### 2. Clone the Repository
```bash
git clone [https://github.com/mdwasikhan54/student-management-api.git](https://github.com/mdwasikhan54/student-management-api.git)
cd student-management-api
```

### 3. Environment Setup

**Option A: Using Poetry (Recommended)**
```bash
poetry install
poetry shell
```

**Option B: Using pip (Standard)**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

pip install fastapi uvicorn passlib[bcrypt]
```

### 4. Fire up the Server 🔥
```bash
uvicorn main:app --reload
```
The API will be live at: `http://127.0.0.1:8000`

---

## 📖 API Endpoints Reference

Explore the endpoints using the interactive Swagger UI at **`/docs`**.

| Method | Endpoint | Description | Status Code | Example Payload |
| :--- | :--- | :--- | :---: | :--- |
| `POST` | `/register` | Register a new system user | `201` | `{"username": "admin", "password": "securePass"}` |
| `POST` | `/students` | Add a new student record | `201` | `{"name": "Wasi", "email": "wasi@dev.com", "age": 22}` |
| `GET` | `/students` | Get list (Supports Search & Pagination) | `200` | `?limit=5&page=1&search=wasi` |
| `GET` | `/students/{id}` | Get specific student details | `200` | - |
| `PATCH` | `/students/{id}` | Update student info partially | `200` | `{"age": 23}` |
| `DELETE` | `/students/{id}` | Remove a student record | `200` | - |

---

## 📂 Project Structure

A modular architecture ensuring separation of concerns.

```bash
Student-Management-API/
├── app/
│   ├── __init__.py
│   └── auth.py          # 🔐 Auth Logic (Registration & Hashing)
├── main.py              # 🚀 Application Entry & Student Routes
├── student.json         # 🗄️ Persistence Layer (Students)
├── users.json           # 🗄️ Persistence Layer (Users)
├── pyproject.toml       # 📦 Dependency Manager (Poetry)
└── README.md            # 📖 Documentation
```

---

## 📸 Code Highlights

**Secure Password Hashing Implementation:**
```python
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password):
    return pwd_context.hash(password)
```

**Efficient Pagination Algorithm:**
```python
# Calculates offset based on page number
offset = (page - 1) * limit
# Slices the data list dynamically
paginated_data = db_data[offset : offset + limit]
```

---

## 🔮 Future Roadmap

Things I plan to add to make this project even better:

- [ ] Integration with **PostgreSQL** or **SQLite** database.
- [ ] Full **JWT Token** implementation for login and route protection.
- [ ] Docker support for containerised deployment.
- [ ] Unit Testing using `pytest`.

---

### 👨‍💻 Developed by [MD Wasi Khan](https://mdwasikhan-portfolio.netlify.app/)

*Aspiring Python Backend Developer | FastAPI Enthusiast*

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/mdwasikhan54)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/mdwasikhan54)
</div>

If you find this project helpful, please drop a ⭐ star on the repo! Contributions and feedback are welcome. 🚀
