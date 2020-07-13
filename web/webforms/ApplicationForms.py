from datetime                     import date
from django                       import forms 
from django.utils.translation     import gettext as _
from web.webmodels.Application    import Application
from django.core.exceptions       import ValidationError
from web.webmodels.Language       import LanguageTestResult

class ApplicationCreationForm(forms.ModelForm):

   def __init__(self, user, *args, **kwargs):

      self.user = user

      super(ApplicationCreationForm, self).__init__(*args, **kwargs)

   class Meta:

      model = Application 
      fields = (
         'fee', 
         'app_type',
         'deadline', 
         'university', 
      ) 

   def clean(self):

      from web.urls import DB_APP_TYPE_POSTGRAD 
      cleaned_data = super(ApplicationCreationForm, self).clean()

      # User needs to verify its account first
      if self.user.is_verified != True: 
         raise ValidationError(_('You need to verify your account to be able to submit an application.'), code = 'Applicant not verified') 

      # No more than one active application of one type is allowed
      if Application.objects.filter(applicant = self.user).filter(app_type = self.cleaned_data['app_type']).exists(): 
         raise ValidationError(_('You cannot have more than one active application of the same type.'), code = 'Active Application Out Of Range') 

      # Postgrad applications are not allowed without a test result
      if self.cleaned_data['app_type'] == DB_APP_TYPE_POSTGRAD and not \
         LanguageTestResult.objects.filter(applicant = self.user).exists(): 
         raise ValidationError(_('You can not submit POSTGRAD applications if you do not provide any language test results.'), code = 'No Language Test Result') 

      current_sprint_id     = cleaned_data['app_type'].get_current_sprint_id()
      application_sprint_id = cleaned_data['app_type'].get_sprint(cleaned_data['deadline']) 

      if application_sprint_id <= current_sprint_id + 1:
         start_date = cleaned_data['app_type'].get_sprint_start_date(current_sprint_id+2) 
         raise ValidationError(_('Your application deadline must be beyond %s (i.e., First day of sprint #%d).' % (start_date, current_sprint_id + 2)), code = 'Application deadline out of range') 
      
      return cleaned_data 

   def save(self, commit=True):

      application = super(ApplicationCreationForm, self).save(commit=False)

      application.applicant  = self.user
      application.created_at = date.today()
      application.fee        = self.cleaned_data['fee'] 
      application.app_type   = self.cleaned_data['app_type'] 
      application.deadline   = self.cleaned_data['deadline'] 
      application.university = self.cleaned_data['university'] 

      if commit:
         application.save()
      return application 
