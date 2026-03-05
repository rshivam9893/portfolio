from django.shortcuts import render
from.models import project

# Create your views here.
def projectview(request):
    projects = project.objects.all()
    return render(request,'project.html',{'projects':projects})