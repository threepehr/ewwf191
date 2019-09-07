from web.webmodels.Scrum                 import Scrum 
from django.urls                         import reverse
from django.views                        import generic
from datetime                            import datetime
from web.webmodels.Application           import Application 
from django.http                         import HttpResponse
from web.webforms.MyUserForms            import UserChangeForm 
from django.contrib.auth.decorators      import login_required
from django.contrib.auth.decorators      import user_passes_test
from django.shortcuts                    import render, redirect
from web.webmodels.Language              import LanguageTestResult 
from web.webforms.ApplicationForms       import ApplicationCreationForm
from web.webforms.LanguageForms          import LanguageTestCreationForm

# dashboard page
@login_required 
def dashboard(request):

   # Initialize user specific data
   user = request.user
   user_is_verified = user.is_verified
      
   update_profile_form  = UserChangeForm(instance = user) 
   new_application_form = ApplicationCreationForm(user = user) 
   new_test_form        = LanguageTestCreationForm(user = user)

   if request.method == 'POST':

      if ('profile' in request.POST):
         print('request.POST:', request.POST)
         update_profile_form  = UserChangeForm(data = request.POST, instance = user)
         if update_profile_form.is_valid():
            update_profile_form.save()
            update_profile_form = UserChangeForm(instance = user) 

      elif ('add_test' in request.POST): 
         print('request.POST:', request.POST)
         new_test_form = LanguageTestCreationForm(user = user, data = request.POST) 
         if new_test_form.is_valid():
            new_test_form.save()
            new_test_form = LanguageTestCreationForm(user = user)

      elif ('add_application' in request.POST): 
         print('request.POST:', request.POST)
         new_application_form = ApplicationCreationForm(user = user, data = request.POST) 
         if new_application_form.is_valid():
            new_application_form.save()
            new_application_form = ApplicationCreationForm(user = user) 

      elif ('delete_test' in request.POST and len(request.POST) == 2):
         print('request.POST:', request.POST)
         LanguageTestResult.objects.filter(applicant = user).get(pk = request.POST.get('delete_test')).delete()

      elif ('delete_application' in request.POST and len(request.POST) == 2):
         print('request.POST:', request.POST)
         Application.objects.filter(applicant = user).get(pk = request.POST.get('delete_application')).delete()

   from web.urls import DB_SCRUM_TYPE_POSTGRAD
   from web.urls import DB_SCRUM_TYPE_IELTS
   from web.urls import DB_SCRUM_TYPE_TOEFL 

   applications = user.applications.all()
   tests        = user.language_test_results.all()

   return render(request, 'accounts/dashboard.html', {

         'user_is_verified'          : user_is_verified,

         'grad_scrum'                : DB_SCRUM_TYPE_POSTGRAD,
         'ielts_scrum'               : DB_SCRUM_TYPE_IELTS,
         'toefl_scrum'               : DB_SCRUM_TYPE_TOEFL,

         'update_profile_form'       : update_profile_form, 

         'tests'                     : tests,
         'applications'              : applications,

         'new_test_form'             : new_test_form,
         'new_application_form'      : new_application_form,
      }
   )

# dashboard page
@login_required 
def activation_resend_view(request):

   user = request.user
   user.send_activation_email(request) 
   return render(request, 'accounts/resend_activation_done.html',) 

