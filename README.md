# AlgoHUB-task-8
### *Copy this entire README.md*
# Capstone Task 8: Notes App with FastAPI + Streamlit + SQLite

A simple full-stack Notes Application built as part of Algohub Internship Task 8.
It uses FastAPI for the backend API, Streamlit for the frontend UI, and SQLite for database storage.

## Features
- **Create Note**: Add a note with title and content
- **View Notes**: See all saved notes
- **Delete Note**: Delete any note by ID
- **REST API**: Full CRUD API built with FastAPI
- **Web UI**: Simple and clean UI built with Streamlit
- **Database**: SQLite database `notes.db` for persistent storage

## Tech Stack
- **Backend**: FastAPI, Uvicorn, SQLAlchemy
- **Frontend**: Streamlit
- **Database**: SQLite
- **Language**: Python 3.9+

## Project Structure
Algohub_task8/
├── backend.py      # FastAPI backend with API endpoints
├── frontend.py     # Streamlit frontend UI
├── testbackend.py  # Pytest test cases for API
├── notes.db        # SQLite database - auto created
└── README.md       # Project documentation

## Installation

1.  Clone or download this project
2.  Open terminal in project folder
3.  Install dependencies:
```bash
pip install fastapi uvicorn sqlalchemy streamlit pytest
## How to Run

You need to run 2 servers in 2 separate terminals:

#### *1. Start Backend Server*
uvicorn backend:app --reload --port 8000
Backend will run at: `http://127.0.0.1:8000`
API Docs: `http://127.0.0.1:8000/docs`

#### *2. Start Frontend Server*
Open a new terminal:
streamlit run frontend.py
Frontend will run at: `http://localhost:8501`

## How to Test

#### *Test UI*
1.  Go to `http://localhost:8501`
2.  Enter Title and Content
3.  Click `Save` to add note
4.  Click `Delete` to remove a note

#### *Test API*
1.  Go to `http://127.0.0.1:8000/docs`
2.  Use Swagger UI to test `POST /notes`, `GET /notes`, `DELETE /notes/{id}`

#### *Run Tests*
pytest testbackend.py -v
## API Endpoints
Method | Endpoint | Description
GET | `/` | Health check
POST | `/notes` | Create a new note
GET | `/notes` | Get all notes
DELETE | `/notes/{note_id}` | Delete a note by ID
## Author
Algohub Internship - Task 8
Date: August 2026

---

### **How to create the file**

1.  Go to `C:\Users\Lenovo\Desktop\My Internship\Algohub_task8`
2.  Right click > New > Text Document > Rename to `README.md`
3.  Open with Notepad > Paste the code above > Save

This README explains everything: what the project does, how to install, how to run, and how to test.

Want me to also make a 2-line "demo video script" you can use when recording your screen for submission?
