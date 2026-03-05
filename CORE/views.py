from django.shortcuts import render,redirect
from django.contrib import messages
from django.conf import settings
from django.core.mail import send_mail

# Create your views here.
def homeview(request):
    return render(request,'home.html')

def aboutview(request):
    return render(request,'about.html')

def contactview(request):
    if request.method == "POST" :
        name = request.POST.get("name")
        mobile = request.POST.get("mobile")
        email = request.POST.get("email")
        message = request.POST.get("message")
        subject = f"New Contact Form Message from {name}"
        body = f"""
        Name: {name}
        Email: {email}
        Contact No: {mobile}

        Message:
        {message}
        """

        send_mail(
            subject,
            body,
            settings.EMAIL_HOST_USER,
            [settings.EMAIL_HOST_USER],  # SEND TO YOU
            fail_silently=False,
        )
        messages.success(request, "Your message has been sent successfully!")
        return redirect('/contact/')
    return render(request,'contact.html')