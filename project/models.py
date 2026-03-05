from django.db import models
# from cloudinary.models import CloudinaryField

# Create your models here.
class project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tech = models.CharField(max_length=300 , blank=True , null= True)
    github_link = models.URLField(blank= True , null= True)
    live_link = models.URLField(max_length=300, null=True, blank=True)
    image = models.ImageField(upload_to='project/', blank=True, null=True) 
    duration = models.CharField(max_length=100)
    # image = models.ImageField(upload_to='project/' , blank= True , null = True)

    def __str__(self):
        return self.title