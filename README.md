# Task Manager Web App

A full-stack task management web application built with **Flask**, **SQLAlchemy**, and **Bootstrap 5**. Users can register, log in, and manage their personal tasks with priorities, due dates, completion statuses, and paginated views in a dark-teal interface.

---

### Task Dashboard
![Task Dashboard](screenshots/browse.png)

### Login & Registration
| Login Page | Register Page |
| :---: | :---: |
| ![Login Page](screenshots/login.png) | ![Register Page](screenshots/register.png) |

### Create
![Task Form](screenshots/home.png)
### Update or Delete tasks
![Update/ Delete Form ](screenshots/update_delete.png)
---

## Features

- **User Authentication:** Secure registration, login, and "Remember Me" session support using Flask-Login and password hashing.
- **Task CRUD:** Create, view, update, mark as completed, and delete tasks.
- **Priorities & Scheduling:** Assign priority levels (`1`–`3`), due dates, and durations to each task.
- **Pagination:** Clean, paginated task list to keep large task sets easy to navigate.
- **Database Seeding:** Includes a `Faker`-powered script to populate the database with sample tasks for testing.
- **Dark Teal UI:** Custom-styled Bootstrap 5 interface with dark cards, high-contrast pagination, and responsive forms.

---

## Tech Stack

- **Backend:** Python, Flask, Flask-SQLAlchemy, Flask-Login, Flask-WTF
- **Frontend:** HTML5, CSS3, Jinja2, Bootstrap 5 (`bootstrap-flask`)
- **Database:** SQLite (with `user_table` and `task_table`)
- **Utilities:** `Faker` (test data seeding), `email-validator` (form email validation)

---

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
   cd your-repo-name
    ```
2. **Create and activate a virtual environment**
    ```bash 
    python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
    ```
3. **Install dependencies**
    ```bash
    python -r install requirements.txt
    ```

## AI Assistance Disclosure
The Login, Register, and Flask-WTF form components (including form validation, templates, and dark-theme styling) were built with the assistance of AI.

