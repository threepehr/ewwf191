from datetime                     import date
from django                       import forms 
from django.utils.translation     import gettext as _
from web.webmodels.Application    import Application
from django.core.exceptions       import ValidationError
from web.webmodels.Language       import LanguageTestResult

class ApplicationCreationForm(forms.ModelForm):

   applicant = None

   def __init__(self, applicant = None, *args, **kwargs):
      self.applicant = applicant 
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

      # No more than one active application of one type is allowed
      # if Application.objects.filter(applicant = self.applicant).filter(app_type = self.cleaned_data['app_type']).exists(): 
      #   raise ValidationError(_('You cannot have more than one active application of the same type.'), code = 'Active Application Out Of Range') 

      # Postgrad applications are not allowed without a test result
      if self.cleaned_data['app_type'] == DB_APP_TYPE_POSTGRAD and not \
         LanguageTestResult.objects.filter(applicant = self.applicant).exists(): 
         raise ValidationError(_('You cannot submit POSTGRAD applications if you do not provide any language test results.'), code = 'No Language Test Result') 
         
   def save(self, commit=True):

      application = super(ApplicationCreationForm, self).save(commit=False)

      application.applicant  = self.applicant
      application.created_at = date.today()
      application.fee        = self.cleaned_data['fee'] 
      application.app_type   = self.cleaned_data['app_type'] 
      application.deadline   = self.cleaned_data['deadline'] 
      application.university = self.cleaned_data['university'] 

      if commit:
         application.save()
      return application 
