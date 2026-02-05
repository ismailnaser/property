from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.


class CustomUser(AbstractUser):
    
    class UserStatus(models.TextChoices):

        AGENT = 'agent',
        CLIENT = 'client'

    phone_number = models.CharField(max_length=20,blank=True,null=True)
    profile_pic = models.ImageField(upload_to='profile_pics/',blank=True,null=True)
    role = models.CharField(max_length=10,choices=UserStatus.choices,default=UserStatus.CLIENT,blank=True,null=True)


    def __str__(self):
        return f"{self.username} - {self.role}"


