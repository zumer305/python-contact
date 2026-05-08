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
            recipient_list=['zumerniaz305@gmail.com'],
        )

    return render(request, 'main/contact.html')