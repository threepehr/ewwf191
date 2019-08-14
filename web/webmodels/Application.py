from datetime                   import date
from web.webmodels.Scrum        import Scrum
from django.db                  import models
from web.webmodels.MyUser       import MyUser 
from django.core.exceptions     import ValidationError
from django.utils.translation   import gettext_lazy as _
from web.webmodels.University   import ProspectUniversity
from django.core.validators     import MinValueValidator, MaxValueValidator

class ApplicationStatus(models.Model):

   name = models.CharField(max_length = 100, null = True, default = None)

   def __str__(self):
      return self.name

class Application(models.Model):

   deadline  = models.DateField(verbose_name = 'Deadline (YYYY-MM-DD)', null = True, default = None)

   fee       = models.DecimalField(max_digits = 3,  decimal_places = 0, verbose_name = 'Estimated Fee (CAD)', 
                  validators=[MinValueValidator(0), MaxValueValidator(500)], default = 0)

   university = models.ForeignKey(ProspectUniversity, on_delete=models.CASCADE, null = True, default = None, 
      related_name = 'applications', related_query_name = 'application') 

   app_type = models.ForeignKey(Scrum, on_delete=models.SET_NULL, null = True, default = None, 
      related_name = 'applications', related_query_name = 'application') 

   applicant = models.ForeignKey(MyUser, on_delete=models.CASCADE, null = True, default = None, 
      related_name = 'applications', related_query_name = 'application') 

   created_at = models.DateField(verbose_name = 'Creation date', null = True, default = None)

   def get_sprint(self):
      return self.app_type.get_sprint((self.deadline))

   def get_score(self):
      return 0

   def get_status(self):

      from web.urls import DB_STATUS_TYPE_ACTIVE
      from web.urls import DB_STATUS_TYPE_QUEUED
      from web.urls import DB_STATUS_TYPE_EXPIRED

      # Get applciation sprint first
      sprint  = self.get_sprint()
   
      # If we have passed application's sprint end date, then mark 
      # application as expired 
      if date.today() > self.app_type.get_sprint_end_date(sprint):
         return DB_STATUS_TYPE_EXPIRED

      # If application deadline is further away from current sprint
      # end date, then mark the applciation as queued    
      if self.deadline > self.app_type.get_current_sprint_end_date(): 
         return DB_STATUS_TYPE_QUEUED 

      # This should work I believe
      return DB_STATUS_TYPE_ACTIVE

   def clean(self):

      # Application deadline can not be in the past or within current 
      # sprint
      curr_sprint_end_date = self.app_type.get_current_sprint_end_date()
      # if (self.deadline <= curr_sprint_end_date): 
      #    raise ValidationError(_('Application deadline cannot be earlier than current sprint end date.' + 
      #       ' Earliest acceptable deadline is: %(date)s'), code = 'Invalid Time',
      #       params = {'date' : str(self.app_type.get_next_sprint_start_date())},)

   def __str__(self):
      return self.app_type.name

