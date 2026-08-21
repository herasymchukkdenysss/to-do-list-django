# To-do List

A Django web application for organizing tasks and grouping them with tags. Users
can create, update, and delete tasks, set deadlines, mark tasks as complete or
incomplete, and manage reusable tags. The project also includes a Django admin
interface and uses Bootstrap 5 through django-crispy-forms for styling.

## Setup

1. Create and activate a virtual environment.
2. Install the project dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set the required environment variables. For local development, for example:

   ```bash
   export SECRET_KEY="replace-with-a-random-secret-key"
   export DEBUG=True
   ```

4. Apply the database migrations and start the development server:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
