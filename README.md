# 🎥 Video REST API with Flask

This repository contains a simple RESTful API for managing video resources using Flask and Flask-RESTful. The API allows users to perform CRUD (Create, Read, Update, Delete) operations on video entries stored in a SQLite database.

---

## 🧠 Features

- RESTful API architecture
- CRUD operations (Create, Read, Update, Delete)
- SQLite database integration
- SQLAlchemy ORM
- Input validation using `reqparse`
- Response serialization using `marshal_with`

---

## 🛠️ Tech Stack

- **Language:** Python
- **Framework:** Flask
- **Database:** SQLite
- **ORM:** Flask-SQLAlchemy

---

## 📁 Project Structure

```
flask-video-rest-api/
│
├── app
│   ├── app.py # Main application file containing the API logic
├── test
│   ├── test.py # Test script to interact with the API (Client-side)
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 How to Run

To run this project on your local machine, follow these steps:

### 1. Clone the Repository

```bash
git clone https://github.com/abidalfrz/flask-video-rest-api.git
cd flask-video-rest-api
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate      # On Linux/macOS
venv\Scripts\activate.bat     # On Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
# Navigate to the app directory
cd app
python app.py

# The API will be accessible at http://localhost:5000
```

### 5. Test the API
```bash
# Open a new terminal and navigate to the test directory
cd test
python test.py
```

---





