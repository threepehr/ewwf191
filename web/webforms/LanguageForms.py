from datetime                     import date
from django                       import forms 
from django.utils.translation     import gettext as _
from django.core.exceptions       import ValidationError
from django.contrib.auth.forms    import UserCreationForm
from web.webmodels.Language       import LanguageTestResult

class LanguageTestCreationForm(forms.ModelForm):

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

      cleaned_data = super(LanguageTestCreationForm, self).clean()

      if LanguageTestResult.objects.filter(applicant = self.applicant).filter(test_type = self.cleaned_data['test_type']).exists():
         raise ValidationError(_('You cannot have more than one test result of the same type.'), code = 'Test Type Overflow')

      return cleaned_data

   def save(self, applicant, commit=True):

      instance = super(LanguageTestCreationForm, self).save(commit = False)

      instance.applicant  = applicant 
      instance.created_at = date.today()
      instance.writing    = self.cleaned_data['writing']
      instance.reading    = self.cleaned_data['reading']
      instance.speaking   = self.cleaned_data['speaking']
      instance.test_type  = self.cleaned_data['test_type']
      instance.listening  = self.cleaned_data['listening']
      
      if commit:
         instance.save()

      return instance 

