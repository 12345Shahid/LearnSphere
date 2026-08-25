# LearnSphere (LMS with Django REST + React)

A robust, full-stack Learning Management System (LMS) combining a Django REST Framework backend with a React frontend. This project demonstrates deep relational database modeling, advanced REST API design, and asynchronous frontend data fetching.

## 🎯 Purpose
To showcase advanced backend architecture, specifically focusing on complex database schema design with Django ORM, exposing it via RESTful ViewSets, and integrating it with a React client.

## 📸 Entity-Relationship Architecture

```mermaid
erDiagram
    padhai_course ||--o{ modulo : "contains"
    padhai_course ||--o{ bharti : "has"
    modulo ||--o{ leccion : "contains"
    leccion ||--o| prashna : "has_one"
    leccion ||--o{ pragati : "tracked_by"
    prashna ||--o{ prashna_q : "contains"
    prashna_q ||--o{ chayan : "has"
    bharti ||--o{ pragati : "has"

    padhai_course {
        int id PK
        string title
        string desc
    }
    modulo {
        int id PK
        string name
        int order
    }
    leccion {
        int id PK
        string title
        string content
    }
    prashna {
        int id PK
        string title
    }
    prashna_q {
        int id PK
        string text
    }
    chayan {
        int id PK
        string text
        boolean is_correct
    }
    bharti {
        int id PK
        datetime enrolled_at
    }
    pragati {
        int id PK
        boolean completed
    }
```

## ✨ Features

- **Deep Relational Data Model**: Features an 8-table relational structure handling everything from Course mapping down to multiple-choice Quiz questions and user Progress tracking.
- **RESTful API**: Exposes the entire database schema cleanly via Django REST Framework `ModelViewSets`.
- **Custom ORM Logic**: Implements specialized override methods (like custom `.save()` rules and `clean()` validation checks) directly within the Django models.
- **React Frontend**: A modular React SPA that fetches nested course data from the Django API using `axios`.

> [!NOTE]
> *Code Style Note: You may occasionally notice unconventional or non-English variable/model naming conventions (e.g., `padhai_course`, `prashna_q`, `bharti`, `chayan`) throughout my repositories. This is an intentional stylistic experiment—a personal signature that adds a layer of character to the underlying robust logic.*

## 🔌 Core API Endpoints

| Endpoint | Methods | Description |
| :--- | :--- | :--- |
| `/api/courses/` | `GET`, `POST` | Manage `padhai_course` records |
| `/api/modules/` | `GET`, `POST` | Manage `modulo` records |
| `/api/lessons/` | `GET`, `POST` | Manage `leccion` records |
| `/api/quizzes/` | `GET`, `POST` | Manage `prashna` records |
| `/api/enrollments/` | `GET`, `POST` | Manage student `bharti` records |
| `/api/progress/` | `GET`, `POST` | Manage student `pragati` updates |

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Node.js (v18+)

### Backend Setup
1. **Clone the repository**:
   ```bash
   git clone https://github.com/12345Shahid/LearnSphere.git
   cd LearnSphere
   ```
2. **Create virtual environment & Install**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install django djangorestframework django-cors-headers
   ```
3. **Run Migrations & Server**:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

### Frontend Setup
1. **Navigate to client**:
   ```bash
   cd learnsphere_frontend
   ```
2. **Install & Run**:
   ```bash
   npm install
   npm run dev
   ```

## 📜 License
MIT License
