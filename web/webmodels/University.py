from django.db                  import models
from django.dispatch            import receiver
from django.contrib.auth.models import AbstractUser
from django.core.validators     import MinValueValidator, MaxValueValidator
from django.dispatch            import receiver
from django.db.models.signals   import post_save

class University(models.Model):

   name   = models.CharField(max_length = 75, default = '')
   rank   = models.PositiveSmallIntegerField(default = 0)
   domain = models.CharField(max_length = 25, default = '')

   def __str__(self):
      return self.name 

class PresentUniversity(University):
  pass

class ProspectUniversity(University):

   fee = models.DecimalField(max_digits = 3,  decimal_places = 0, 
     verbose_name = 'Application Fee', validators=[MinValueValidator(25), 
     MaxValueValidator(250)], default = 25)

   gpa = models.DecimalField(max_digits = 3,  decimal_places = 2, verbose_name = 'Minimum GPA required (Out of 4)', 
      validators=[MinValueValidator(3), MaxValueValidator(4)], default = 3)

class Fee(models.Model): 
   pass 

class UniversityApplicationFee(Fee): 

   name      = 'University Application Fee' 
   fee       = models.DecimalField(max_digits = 3,  decimal_places = 0, verbose_name = 'Application Fee', 
                  validators=[MinValueValidator(25), MaxValueValidator(250)], default = 25)
   university = models.OneToOneField(ProspectUniversity, on_delete=models.CASCADE, related_name = 'application_fee') 

   def __str__(self):
      return self.university.name

@receiver(post_save, sender=ProspectUniversity)
def create_application_fee(sender, instance, created, **kwargs):
    if created:
        UniversityApplicationFee.objects.create(university = instance)

@receiver(post_save, sender=ProspectUniversity)
def save_application_fee(sender, instance, **kwargs):
    instance.application_fee.save()

