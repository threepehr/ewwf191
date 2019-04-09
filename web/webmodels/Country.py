

from django.db                  import models
from django.dispatch            import receiver
from django.contrib.auth.models import AbstractUser

class Country(models.Model):

   name    = models.CharField(max_length = 100, default = '')
   region  = models.DecimalField(max_digits = 1, decimal_places = 0, default = 1)

   def __str__(self):
      return self.name 

