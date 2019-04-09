
from django.db                  import models
from django.dispatch            import receiver
from django.contrib.auth.models import AbstractUser

class Province(models.Model):

   name    = models.CharField(max_length = 100, default = '')
   region  = models.DecimalField(max_digits = 1, decimal_places = 0, default = 1)
   weight0 = models.DecimalField(max_digits = 4, decimal_places = 2, default = 1.00)
   weight1 = models.DecimalField(max_digits = 4, decimal_places = 2, default = 1.00)
   weight2 = models.DecimalField(max_digits = 4, decimal_places = 2, default = 1.00)

   def __str__(self):
      return self.name 
