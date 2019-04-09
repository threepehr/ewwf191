from datetime                   import date
from django.db                  import models
from web.webmodels.MyUser       import MyUser
from django.utils.translation   import gettext as _
from django.core.exceptions     import ValidationError
from web.webmodels.University   import ProspectUniversity
from django.core.validators     import MinValueValidator, MaxValueValidator

import math

class TestType(models.Model):

   name = models.CharField(max_length = 100, null = True, default = None)

   def __str__(self):
      return self.name

class Language(models.Model):

   created_at = models.DateField(verbose_name = 'Creation date', null = True, default = None)

   listening  = models.DecimalField(max_digits = 3,  decimal_places = 1, verbose_name = 'Listening Score', default = 0, 
      validators=[MaxValueValidator(30), MinValueValidator(0)])
   reading    = models.DecimalField(max_digits = 3,  decimal_places = 1, verbose_name = 'Reading Score',   default = 0,
      validators=[MaxValueValidator(30), MinValueValidator(0)])
   speaking   = models.DecimalField(max_digits = 3,  decimal_places = 1, verbose_name = 'Speaking Score',  default = 0,
      validators=[MaxValueValidator(30), MinValueValidator(0)])
   writing    = models.DecimalField(max_digits = 3,  decimal_places = 1, verbose_name = 'Writing Score',   default = 0,
      validators=[MaxValueValidator(30), MinValueValidator(0)])

class LanguageTestRequirement(Language): 

   test_type = models.ForeignKey(TestType, null = True, on_delete = models.SET_NULL, related_name = 'test_requirement_types', related_query_name = 'test_requirement_type', default = None)
   university = models.ForeignKey(ProspectUniversity, on_delete = models.CASCADE, related_name = 'language_test_requirements', related_query_name = 'language_test_requirement') 

   def __str__(self):
      return self.test_type.name

class LanguageTestResult(Language):

   test_date = models.DateField(verbose_name = 'Test Date (YYYY-MM-DD)', null = True, default = None)
   test_type = models.ForeignKey(TestType, null = True, on_delete = models.SET_NULL, related_name = 'test_result_types', related_query_name = 'test_result_type', default = None)
   applicant = models.ForeignKey(MyUser, on_delete = models.CASCADE, related_name = 'language_test_results', related_query_name = 'language_test_result') 

   def __str__(self):
      return self.test_type.name

   def clean(self):

      # Test date cannot be in future
      if self.test_date > date.today(): 
         raise ValidationError(_('Test date cannot be in future.'), code = 'Invalid Test Date')

      # Test date cannot be more than two years old 
      if (date.today() - self.test_date).days > 730: # 2 years 
         raise ValidationError(_('Test date cannot be more than 2 years old.'), code = 'Invalid Test Date')

      # No decimal field for TOEFL
      if self.test_type.name == 'TOEFL':
         if float(self.listening) % 1 != 0 or float(self.writing) % 1 != 0 or \
            float(self.speaking) % 1 != 0 or float(self.reading) % 1 != 0: 
            raise ValidationError(_('Individual scores cannot be a decimal number.'), code = 'Invalid Test Score')

      # Result cannot be over 9 for ielts
      if self.test_type.name == 'IELTS':
         if self.listening > 9 or self.writing > 9 or self.speaking > 9 or self.reading > 9: 
            raise ValidationError(_('Individual scores cannot be over 9.'), code = 'Invalid Test Score')

      # Decimal digit can only be 5
      if self.test_type.name == 'IELTS':
         if float(self.listening) % 0.5 != 0 or float(self.writing) % 0.5 != 0 or \
            float(self.speaking) % 0.5 != 0 or float(self.reading) % 0.5 != 0: 
            raise ValidationError(_('Decimal digit can only be 5.'), code = 'Invalid Test Score')

