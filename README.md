# Leave Management Django Project

## Features
- User registration and login
- Employees can create, view, update, and delete their own leave requests
- Staff (HR) can approve/reject any request
- Superuser can override and delete any request
- Bootstrap UI for all forms and pages
- Ready for deployment on Render

## Usage

### Local Development
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Apply migrations:
   ```
   python manage.py migrate
   ```
3. Create a superuser:
   ```
   python manage.py createsuperuser
   ```
4. Run the server:
   ```
   python manage.py runserver
   ```
5. Open your browser at [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

### Registration & Login
- Register at `/register/` or use the Register link on the login page or navbar.
- Login at `/accounts/login/`.
- After login, you are redirected to the leave list.

### Deployment (Render)
- Push your code to GitHub.
- Create a new Web Service on Render and connect your repo.
- Set build command: `pip install -r requirements.txt`
- Set start command: `gunicorn leave_management.wsgi:application`
- Add env var: `DJANGO_SETTINGS_MODULE=leave_management.settings`
- (Optional) Set up PostgreSQL and update settings if needed.
- Run `python manage.py collectstatic` before deploying or as a build step.

### Troubleshooting Registration
- Use a unique username and a strong password (e.g., `Testuser123!`).
- If registration fails, check for error messages on the registration page.
- Password must meet Django’s default requirements (min length, not too common, etc.).

## License
MIT
