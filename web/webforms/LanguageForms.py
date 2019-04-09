from datetime                     import date
from django                       import forms 
from django.utils.translation     import gettext as _
from django.core.exceptions       import ValidationError
from django.contrib.auth.forms    import UserCreationForm
from web.webmodels.Language       import LanguageTestResult

class LanguageTestCreationForm(forms.ModelForm):

   applicant = None

   def __init__(self, applicant = None, *args, **kwargs):
      self.applicant = applicant 
      super(LanguageTestCreationForm, self).__init__(*args, **kwargs)

   class Meta:

      model = LanguageTestResult 
      fields = (
         'reading', 
         'writing',    
         'speaking',
         'test_type',
         'listening', 
         'test_date',
      )

   def clean(self):

      if LanguageTestResult.objects.filter(applicant = self.applicant).filter(test_type = self.cleaned_data['test_type']).exists():
         raise ValidationError(_('You cannot have more than one test result of the same type.'), code = 'Test Type Overflow')

   def save(self, commit=True):

      test = super(LanguageTestCreationForm, self).save(commit = False)

      test.applicant  = self.applicant 
      test.created_at = date.today()
      test.writing    = self.cleaned_data['writing']
      test.reading    = self.cleaned_data['reading']
      test.speaking   = self.cleaned_data['speaking']
      test.test_type  = self.cleaned_data['test_type']
      test.listening  = self.cleaned_data['listening']
      
      if commit:
         test.save()
      return test 
