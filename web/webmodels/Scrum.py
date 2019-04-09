from datetime  import date 
from django.db import models
from datetime  import timedelta 

class Scrum(models.Model):

   name = models.CharField(max_length = 50, default = '')

   # DevScrum sprint period: We use 6 weeks fixed sprint periods 
   period = models.PositiveSmallIntegerField(verbose_name = 'Sprint period', default = 42)

   # Scrum creation date 
   start_date = models.DateField(verbose_name = 'Sprint starting date (YYYY-MM-DD)', default = date(2018, 6, 25))

   # Returns days passed since the scrum creation date
   def get_total_days_passed(self):
      return (date.today() - self.start_date).days

   # Returns current sprint number
   def get_current_sprint_id(self):
      return self.get_total_days_passed()//self.period

   # Returns current sprint start date
   def get_current_sprint_start_date(self):
      return self.start_date + timedelta(days = self.get_current_sprint_id() * self.period)

   # Returns number of days passed in current sprint 
   def get_current_sprint_day(self):
      return (date.today() - self.get_current_sprint_start_date()).days

   # Returns current sprint end date
   def get_current_sprint_end_date(self):
      return self.get_current_sprint_start_date() + timedelta(days = self.period - 1) 

   # Returns next sprint start date
   def get_next_sprint_start_date(self):
      return self.get_current_sprint_start_date() + timedelta(days = self.period) 

   # Returns next sprint end date
   def get_next_sprint_end_date(self):
      return self.get_current_sprint_end_date() + timedelta(days = self.period - 1) 

   def get_sprint(self, deadline):
      return (deadline - self.start_date).days//self.period

   def get_sprint_start_date(self, sprint_id):
      return self.start_date + timedelta(days = sprint_id * self.period)

   def get_sprint_end_date(self, sprint_id):
      return self.get_sprint_start_date(sprint_id) + timedelta(days = self.period - 1) 

   def get_sprint_day(self, sprint_id):
      return (date.today() - self.get_sprint_start_date(sprint_id)).days
      
   def get_current_sprint_info(self):
      
      info = {} 

      info['id']  = self.get_current_sprint_id()
      info['day'] = self.get_current_sprint_day()
      info['end_date'] = self.get_current_sprint_end_date()
      info['start_date'] = self.get_current_sprint_start_date()

      return info

   def get_sprint_info(self, sprint_id):

      info = {}

      info['id']  = sprint_id 
      info['day'] = self.get_sprint_day(sprint_id)
      info['end_date'] = self.get_sprint_end_date(sprint_id)
      info['start_date'] = self.get_sprint_start_date(sprint_id)

      return info

   def __str__(self):
      return self.name
  
