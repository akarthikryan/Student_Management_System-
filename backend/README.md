# Backend setup

1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Optional PostgreSQL: copy `.env.example` to `.env` and set the DB values. Django loads this `.env` file automatically. Without `DB_NAME`, SQLite is used for quick local testing.
4. Create database `student_management` in PostgreSQL if using PostgreSQL.
5. Run `python manage.py makemigrations school`, `python manage.py migrate`.
6. Create an admin: `python manage.py createsuperuser`.
7. Start: `python manage.py runserver`.

API endpoints:
- POST `/api/auth/token/` with `username` and `password`
- POST `/api/auth/refresh/`
- GET `/api/dashboard/`
- CRUD `/api/students/`, `/api/courses/`, `/api/enrollments/`

All API endpoints except token obtain/refresh require a valid access token.
