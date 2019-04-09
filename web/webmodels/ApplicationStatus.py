from django.db import models

class ApplicationStatus(models.Model):

   name = models.CharField(max_length = 100, null = True, default = None)

   def __str__(self):
      return self.name

