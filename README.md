# Django Contact Site

Simple beginner-friendly Django project with Home, About and Contact pages.

This repository demonstrates:

- Project and app creation
- URL routing
- Views and templates
- Base template inheritance (navbar + footer)
- A styled contact form (Name, Phone, Email, Message)
- Sending email to admin on form submit

---

## What you'll get

- Home page
- About page
- Contact page with a working form
- `base.html` with navbar and footer and CSS
- Instructions to configure email (SMTP / Gmail)

---

## Prerequisites

- Python 3.8+
- pip
- Basic command-line knowledge
- (Optional) Gmail account with App Password for SMTP

---

## Quick setup (commands)

Create a virtual environment (recommended):

```powershell
python -m venv venv
```

Activate it:

Windows PowerShell:

```powershell
.\\venv\\Scripts\\Activate.ps1
```

Windows CMD:

```cmd
.\\venv\\Scripts\\activate
```

Install Django:

```powershell
pip install django
```

Create project and app (if you haven't already):

```powershell
django-admin startproject myproject
cd myproject
python manage.py startapp main
```

Run migrations and start server:

```powershell
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

---

## Register the app

Open `myproject/settings.py` and add the app to `INSTALLED_APPS`:

```py
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'main',
]
```

This tells Django that `main` is part of the project.

---

## Templates structure

Create the folder structure inside the `main` app:

```
main/
  templates/
    main/
      base.html
      home.html
      about.html
      contact.html
```

`base.html` will hold the navbar, footer and shared CSS; other templates will extend it.

---

## Views

Put this code in `main/views.py`:

```py
from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings

def home(request):
    return render(request, 'main/home.html')

def about(request):
    return render(request, 'main/about.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        message = request.POST.get('message')

        full_message = f"""
Name: {name}
Phone: {phone}
Email: {email}

Message:
{message}
"""

        send_mail(
            subject='New Contact Form Message',
            message=full_message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=['admin@gmail.com'],  # change to real admin email
        )

    return render(request, 'main/contact.html')
```

Explanation (sath sath kya ho raha hai):

- `request.method == 'POST'` checks if the form was submitted.
- `request.POST.get('name')` reads form input named `name`.
- `send_mail` asks Django to send the email using configured SMTP settings.

---

## URLs

Create `main/urls.py`:

```py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
```

Include app URLs in `myproject/urls.py`:

```py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls')),
]
```

---

## Templates (HTML + CSS)

Below are the four templates (use these exact files under `main/templates/main/`).

### `base.html`

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <title>Django Website</title>
    <style>
      * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
        font-family: Arial;
      }
      body {
        background: #f4f4f4;
      }
      nav {
        background: #222;
        padding: 20px;
        display: flex;
        justify-content: center;
        gap: 30px;
      }
      nav a {
        color: white;
        text-decoration: none;
        font-size: 18px;
        transition: 0.3s;
      }
      nav a:hover {
        color: orange;
      }
      .container {
        width: 80%;
        margin: auto;
        min-height: 80vh;
        padding: 40px 0;
      }
      footer {
        background: #222;
        color: white;
        text-align: center;
        padding: 20px;
      }
      h1 {
        margin-bottom: 20px;
        color: #222;
      }
      p {
        font-size: 18px;
        line-height: 30px;
      }
    </style>
  </head>
  <body>
    <nav>
      <a href="/">Home</a>
      <a href="/about/">About</a>
      <a href="/contact/">Contact</a>
    </nav>
    <div class="container">{% block content %} {% endblock %}</div>
    <footer>
      <p>My Django Website</p>
    </footer>
  </body>
</html>
```

### `home.html`

```html
{% extends 'main/base.html' %} {% block content %}
<h1>Home Page</h1>
<p>
  Welcome to our Django website. This is the home page of our project. Here we
  are learning Django template inheritance, navbar, footer, routing and styling.
</p>
<br />
<p>
  Django makes web development fast and easy. We can create dynamic websites
  with less code.
</p>
{% endblock %}
```

### `about.html`

```html
{% extends 'main/base.html' %} {% block content %}
<h1>About Page</h1>
<p>
  This is the about page. Our website is created using Django framework. We are
  learning how templates work in Django and how multiple pages use one base
  template.
</p>
<br />
<p>
  Template inheritance helps us avoid writing same navbar and footer again and
  again.
</p>
{% endblock %}
```

### `contact.html`

```html
{% extends 'main/base.html' %} {% block content %}
<style>
  .contact-box {
    width: 500px;
    margin: auto;
    background: white;
    padding: 30px;
    border-radius: 10px;
    box-shadow: 0 0 10px rgba(0, 0, 0, 0.2);
  }
  .contact-box input,
  .contact-box textarea {
    width: 100%;
    padding: 12px;
    margin-top: 10px;
    margin-bottom: 20px;
    border: 1px solid #ccc;
    border-radius: 5px;
    font-size: 16px;
  }
  .contact-box textarea {
    height: 120px;
    resize: none;
  }
  .contact-box button {
    width: 100%;
    padding: 12px;
    border: none;
    background: #222;
    color: white;
    font-size: 18px;
    cursor: pointer;
    border-radius: 5px;
    transition: 0.3s;
  }
  .contact-box button:hover {
    background: orange;
  }
</style>
<div class="contact-box">
  <h1>Contact Us</h1>
  <form method="POST">
    {% csrf_token %}
    <input type="text" name="name" placeholder="Enter Your Name" required />
    <input type="text" name="phone" placeholder="Enter Phone Number" required />
    <input type="email" name="email" placeholder="Enter Email" required />
    <textarea name="message" placeholder="Enter Message" required></textarea>
    <button type="submit">Send Message</button>
  </form>
</div>
{% endblock %}
```

---

## Email configuration

Edit `myproject/settings.py` and add these settings (for Gmail SMTP):

```py
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'yourgmail@gmail.com'
EMAIL_HOST_PASSWORD = 'your_app_password'
```

Notes:

- For development you can instead use the console backend which prints emails to the terminal:

```py
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

- If you use Gmail with SMTP, create an App Password (enable 2FA) and use it for `EMAIL_HOST_PASSWORD`.

---

## Testing

- Start the server and open `http://127.0.0.1:8000/`.
- Submit the contact form.
- If `console` backend is set, the email will appear in the terminal running `runserver`.
- If SMTP is configured, the admin email in `recipient_list` will receive the message.

---

## Next improvements (suggested)

1. Use Django `forms.py` for validation and cleaner form handling.
2. Save messages to the database by adding a `Contact` model.
3. Show success messages using Django `messages` framework after submit.
4. Move CSS into `static/` files and serve them properly.

---

## Short Urdu summary (sath sath kya ho raha hai)

- Project aur `main` app banaya gaya.
- `base.html` me navbar/footer aur shared CSS rakha.
- Har page `base.html` ko extend karta hai aur apna content `{% block content %}` me deta hai.
- `contact` view form data leti hai aur `send_mail` se admin ko email bhejti hai.

---

If you want, I can:

- add a `forms.py` and validation now
- save contact messages to the database
- add `README.md` to repo (done)

File created: `python-contact/README.md`
