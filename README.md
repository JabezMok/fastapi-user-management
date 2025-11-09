# User Management API

A simple backend application built with **FastAPI**, featuring user CRUD operations, validation, logging, testing, and cloud deployment.

---

## Overview

The API supports:

- Retrieve all users  
- Add new users  
- Delete existing users  

---

## Tech Stack & Rationale

- **FastAPI** – lightweight, async-ready, easy validation via Pydantic  
- **Pydantic** – automatic request validation and type checking  
- **Docker** – consistent packaging and deployment  
- **Google Cloud** – used for deployment (using free credits available)  
- **Pytest** – for testing success and error cases  

---

## Project Structure

```
app/
 ├── main.py          # API routes
 ├── models.py        # Data models (validation)
 ├── services.py      # Business logic
 ├── dependencies.py  # Dependency injection
 ├── logger.py        # Logging setup
 ├── data.json        # Data storage
 └── logs/
tests/
 └── test_user_service.py
Dockerfile
requirements.txt
```

---

## Setup & Run

```bash
git clone https://github.com/<your-username>/backend_project.git
cd backend_project
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**Access:**  
- Root: [http://localhost:8000/](http://localhost:8000/)  
- Docs: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Testing

```bash
pytest
```

---

## Deployment (Google Cloud)

Deployed on a **Google Cloud VM** running a **Docker container**.  
App is accessible via the public IP address

---

## Logging

Logs are written to:  
```
app/logs/app.log
```

They include:
- **INFO** – successful actions  
- **WARNING** – validation issues  
- **ERROR** – system or logic errors  

---

## Author

Developed by **Jabez Mok**  
Deployed on Google Cloud using FastAPI and Docker
