from django.db import models
# from cloudinary.models import CloudinaryField

# Create your models here.
class Certificate(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tech = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='certificates/', blank=True, null=True) 
    duration = models.CharField(max_length=100)

    def __str__(self):
        return self.title