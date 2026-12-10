# Lab 6: Introduction to Django and Flask Web Frameworks

**Course:** Fall 2025  
**Lab:** 6  
**Topic:** Introduction to Django and Flask Web Frameworks

## 1. Overview

This lab demonstrates the basic features of two Python web frameworks: Flask and Django. The applications were developed and tested locally.

- **Flask** is used to demonstrate URL routing, dynamic routes, Jinja2 templates, and an HTML form.
- **Django** is used to demonstrate project and app structure, URL routing, Django templates, a database model, the admin interface, and displaying saved records.

## 2. Technologies Used

- Python
- Flask
- Django
- Jinja2
- Django Template Language
- SQLite
- HTML

## 3. Part 1 — Flask Web Application

### Features Implemented

1. The home route (`/`) displays **“Welcome to Flask!”**.
2. The dynamic route (`/hello/<name>`) displays a personalized greeting using the `hello.html` Jinja2 template.
3. The homepage contains a form where a user can enter their name.
4. Submitting the form sends the name to the `/greet` route and displays the personalized greeting.

### Run the Flask Application

Open a terminal in the `flask_app` directory and run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000/` in a browser.

### Flask Output Screenshots

**Flask homepage**

![Flask homepage](output/flask_home.png)

**Personalized greeting after form submission**

![Flask form greeting](output/flask_form_greeting.webp)

**Dynamic greeting route**

![Flask dynamic route](output/flask_dynamic_route.webp)

## 4. Part 2 — Django Web Application

### Features Implemented

1. The homepage (`/`) displays **“Hello from Django!”**.
2. The dynamic URL (`/greet/<name>/`) displays a personalized greeting using a Django template.
3. A `Message` model is defined with a text field.
4. The `Message` model is registered in the Django admin panel.
5. Messages can be added through the admin interface.
6. The `/messages/` view retrieves and displays saved `Message` records.

### Run the Django Application

Open a terminal in the `django_project` directory and run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

To add messages:

1. Visit `http://127.0.0.1:8000/admin/`.
2. Sign in using the superuser account.
3. Under **Greetings**, open **Messages** and select **Add**.
4. Enter a message and save it.
5. Visit `http://127.0.0.1:8000/messages/` to view the saved messages.

### Django Output Screenshots

**Django homepage**

![Django homepage](output/django_homepage.webp)

**Dynamic greeting route**

![Django dynamic greeting](output/django_dynamic_greeting.webp)

**Messages page before adding records**

![Empty messages page](output/django_messages_empty_before_adding.webp)

**Django admin showing the saved records**

![Django admin messages](output/django_admin_messages.webp)

**Messages page after adding records**

![Saved messages page](output/django_messages_after_adding.webp)

The final screenshots show two saved message records:
- Welcome to Django!
- This is my Lab 6 project.

The earlier empty-list screenshot is included to document the page before records were added.

## 5. Project Structure

The main project is organized as follows:

```text
Lab6_Django_Flask/
├── README.md
├── flask_app/
│   ├── app.py
│   ├── requirements.txt
│   └── templates/
│       ├── index.html
│       └── hello.html
├── django_project/
│   ├── manage.py
│   ├── requirements.txt
│   ├── config/
│   └── greetings/
│       ├── admin.py
│       ├── models.py
│       ├── views.py
│       ├── migrations/
│       └── templates/
└── output/
    ├── flask_home.png
    ├── flask_form_greeting.webp
    ├── flask_dynamic_route.webp
    ├── django_homepage.webp
    ├── django_dynamic_greeting.webp
    ├── django_messages_empty_before_adding.webp
    ├── django_admin_messages.webp
    └── django_messages_after_adding.webp
```

## 6. Flask and Django Comparison

| Feature | Flask | Django |
|---|---|---|
| Framework type | Lightweight microframework | Full-featured framework |
| URL routing | Flask route decorators | Django URL patterns |
| Templates | Jinja2 | Django Template Language |
| Views | Route functions | View functions |
| Database model | Not required in this lab | Django `Message` model |
| Admin panel | Not included by default | Built-in admin interface |

Flask requires a smaller amount of setup and provides flexibility for simple applications. Django includes more built-in functionality, such as an ORM and an administration interface, making it suitable for larger applications.

## 7. Conclusion

This lab provided practical experience with Flask and Django by building and running a basic web application in each framework. The Flask application demonstrated routing, dynamic URL parameters, Jinja2 templating, and form handling. The Django application demonstrated project and app configuration, URL patterns, template rendering, database model creation, admin registration, and displaying saved messages. Both applications were run locally and their outputs were captured in the `output` folder.

## 8. Submission

- GitHub repository: **Add your repository URL here**
- Output screenshots: included in the `output/` folder.
