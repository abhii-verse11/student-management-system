# Student Management System

**Python | Flask | MySQL | HTML | CSS**

A web-based Student Management System to maintain student records in a MySQL database. The application provides CRUD (Create, Read, Update, Delete) operations, search, and a dashboard with basic student statistics.

## Resume alignment

**Student Management System | Python, MySQL**
- Developed a student record management application using Python and MySQL.
- Implemented CRUD operations to add, view, update and delete student information.
- Added search functionality and a dashboard to view student statistics.
- Built a simple web interface using Flask, HTML and CSS.

Only list features you have run and can explain during an interview.

## Features

- Dashboard with total students, course count and first-year count.
- Add, view, edit and delete student records.
- Search by student ID, name, email or course.
- MySQL persistence with unique email constraint.
- Parameterized SQL queries.
- Input validation and basic error handling.
- Responsive HTML/CSS interface.

## Project structure

```text
Student-Management-System/
├── app/
│   ├── __init__.py
│   ├── db.py
│   ├── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── students.html
│   │   └── student_form.html
│   └── static/style.css
├── database/schema.sql
├── tests/
├── .env.example
├── .gitignore
├── Procfile
├── README.md
├── requirements.txt
└── run.py
```

## Requirements

- Python 3.10+
- MySQL Server 8+
- pip

## Setup on Windows

1. Install and start MySQL Server. You can use MySQL Workbench to run the SQL script.
2. Extract the project and open the folder in VS Code.
3. Create a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create the database and table. In MySQL Workbench, open `database/schema.sql` and execute it. It creates the database, table and three optional sample records.

6. Copy `.env.example` to `.env` and enter your local MySQL credentials:

```env
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=student_management
FLASK_SECRET_KEY=replace-with-a-long-random-secret
```

7. Start the application:

```bash
python run.py
```

8. Open http://127.0.0.1:5000 in your browser.

## Database design

`students` table:

| Column | Type | Description |
|---|---|---|
| id | INT, primary key | Auto-generated student ID |
| name | VARCHAR(100) | Student full name |
| email | VARCHAR(150), unique | Student email |
| course | VARCHAR(100) | Course or department |
| year | TINYINT | Academic year (1–8) |
| phone | VARCHAR(20) | Optional phone |
| created_at | TIMESTAMP | Record creation time |
| updated_at | TIMESTAMP | Last update time |

## How it works

1. The user submits a form in the Flask web interface.
2. Flask validates the input.
3. The database helper obtains a connection from a MySQL connection pool.
4. Parameterized SQL statements perform database operations.
5. Updated records are displayed in the dashboard and student directory.

## Deployment

This application requires a reachable MySQL database. For online deployment:
1. Push the code to GitHub.
2. Choose a Python web host that supports environment variables and outbound MySQL connections.
3. Set the build command to `pip install -r requirements.txt`.
4. Set the start command to `gunicorn run:app`.
5. Configure `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` and `FLASK_SECRET_KEY` in the host's secret/environment settings.
6. Ensure the database allows connections from the hosting provider, preferably using TLS and restricted network access.

The included Procfile is a starting point, not proof that the application is already deployed. Do not expose your database credentials in GitHub.

## Security and limitations

- The app uses parameterized SQL queries to reduce SQL injection risk.
- `.env` is ignored by Git; never commit secrets.
- This starter portfolio app does not include authentication or role-based authorization. Do not expose it publicly with real student data until authentication, authorization, CSRF protection, HTTPS and privacy controls are added.
- Use fictional/sample data for demos.

## Tests

The test folder is reserved for database-independent validation tests. MySQL integration tests require a running test database and should be added before production use.

## Future improvements

- Admin login and role-based access.
- Attendance and marks management.
- Export student lists to CSV.
- Pagination and advanced filters.
- Audit logs and database backups.
