from django.db import models

# Create your models here.
class JobseekerProfile(models.Model):
    name = models.CharField(max_length=200)
    qualification = models.CharField(max_length=200)
    hobbies = models.TextField(max_length=200)
    skills = models.TextField(max_length=200)
    address = models.TextField(max_length=200)
    profile_photo = models.ImageField(upload_to='profile_pics')
    def __str__(self):
        return self.name