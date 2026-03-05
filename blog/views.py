from django.shortcuts import render
from .models import *


def certificate_list_view(request):
    certificates = Certificate.objects.all().order_by('-id')
    return render(request, 'blog.html', {
        'certificates': certificates
    })