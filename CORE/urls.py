from django.contrib import admin
from django.urls import path
from . import views
from django.urls import include

urlpatterns = [
    path('',views.homeview,name='home'),
    path('about/',views.aboutview,name='about'),
    path('contact/',views.contactview,name='contact'),
    
]
