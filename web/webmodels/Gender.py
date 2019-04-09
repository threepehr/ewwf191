
from django.db                  import models
from django.dispatch            import receiver
from django.contrib.auth.models import AbstractUser

class Gender(models.Model):

   name    = models.CharField(max_length = 10, null = True)

   def __str__(self):
      return self.name 
