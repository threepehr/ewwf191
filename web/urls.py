from django.utils         import six
from django.contrib       import admin
from web.webmodels.Scrum  import Scrum 
from django.views.generic import TemplateView
from django.urls          import include, path, reverse_lazy

from web.webviews.dashboard    import dashboard
from web.webviews.scrumboard   import scrumboard
from django.contrib.auth.views import LogoutView
from web.webmodels.Application import Application

from web.webmodels.ApplicationStatus import ApplicationStatus
from django.contrib.auth.tokens      import PasswordResetTokenGenerator

from django.contrib.auth.views import PasswordResetView
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.views import PasswordResetDoneView
from django.contrib.auth.views import PasswordChangeDoneView
from django.contrib.auth.views import PasswordResetConfirmView
from django.contrib.auth.views import PasswordResetCompleteView

from web.webviews.auth    import MyLoginView, MyLogoutView
from web.webviews.auth    import pending, sign_up, activate, MyPasswordResetView

app_name = 'web'

token_generator          = None

DB_SCRUM_TYPES           = {}
DB_SCRUM_TYPE_IELTS      = None
DB_SCRUM_TYPE_TOEFL      = None
DB_SCRUM_TYPE_POSTGRAD   = None

DB_APP_TYPES             = {}
DB_APP_TYPE_IELTS        = None
DB_APP_TYPE_TOEFL        = None
DB_APP_TYPE_POSTGRAD     = None

DB_STATUS_TYPES          = {}
DB_STATUS_TYPE_ACTIVE    = None
DB_STATUS_TYPE_QUEUED    = None
DB_STATUS_TYPE_POSTGRAD  = None

urlpatterns = [

   path('index/',                         TemplateView.as_view(template_name='index.html'),        name='index'),
   path('organization/faq/',              TemplateView.as_view(template_name='faq.html'),          name='faq'),
   path('what-we-do/about/',              TemplateView.as_view(template_name='about.html'),        name='about'),
   path('organization/contanct/',         TemplateView.as_view(template_name='contact.html'),      name='contact'),
   path('how-you-can-help/donate/',       TemplateView.as_view(template_name='donate.html'),       name='donate'),
   path('how-you-can-help/get-involved/', TemplateView.as_view(template_name='get-involved.html'), name='get-involved'),
   path('organization/blog/',             TemplateView.as_view(template_name='blog.html'),         name='blog'),

   path('accounts/signup/', sign_up, name='signup'),
   path('accounts/dashboard/', dashboard, name='dashboard'),
   path('accounts/scrumboard/<str:scrum_type>/', scrumboard, name='scrumboard'),

   path('accounts/activation/pending/<str:epoch>/', pending,  name='pending'),
   path('accounts/activate/<uidb64>/<token>/', activate, name='activate'),

   path('accounts/signout/', MyLogoutView.as_view(), name='signout'),
   path('accounts/signin/',  MyLoginView.as_view(template_name='accounts/signin.html', redirect_field_name = 'dashboard'),  name='signin'),

   path('accounts/password_change/',         PasswordChangeView.as_view(template_name='accounts/password_change_form.html', 
                                                success_url=reverse_lazy('web:password_change_done')),                                   name='password_change'),
   path('accounts/password_change/done/',    PasswordChangeDoneView.as_view(template_name='accounts/password_change_done.html'),         name='password_change_done'),
   path('accounts/password_reset/done/',     PasswordResetDoneView.as_view(template_name='accounts/password_reset_done.html'),           name='password_reset_done'),
   path('accounts/password_reset/',          MyPasswordResetView.as_view(template_name='accounts/password_reset_form.html',
                                                email_template_name='accounts/password_reset_email.html',
                                                success_url=reverse_lazy('web:password_reset_done')),                                    name='password_reset'),
   path('accounts/reset/<uidb64>/<token>/',  PasswordResetConfirmView.as_view(template_name='accounts/password_reset_confirm.html',
                                                success_url=reverse_lazy('web:password_reset_complete')),                                name='password_reset_confirm'),
   path('accounts/reset/done/',              PasswordResetCompleteView.as_view(template_name='accounts/password_reset_complete.html'),   name='password_reset_complete'),

]

handler404 = 'web.views.handler404'
handler500 = 'web.views.handler500'

class TokenGenerator(PasswordResetTokenGenerator):
   def _make_hash_value(self, user, timestamp):
      return (
         six.text_type(user.pk) + six.text_type(timestamp) + six.text_type(user.is_active)
      )

def dev_init():

   from web.webmodels.Scrum              import Scrum 
   from web.webmodels.ApplicationStatus  import ApplicationStatus

   global token_generator 

   global DB_SCRUM_TYPES
   global DB_SCRUM_TYPE_IELTS 
   global DB_SCRUM_TYPE_TOEFL 
   global DB_SCRUM_TYPE_POSTGRAD

   global DB_APP_TYPES
   global DB_APP_TYPE_IELTS
   global DB_APP_TYPE_TOEFL
   global DB_APP_TYPE_POSTGRAD

   global DB_STATUS_TYPES
   global DB_STATUS_TYPE_ACTIVE 
   global DB_STATUS_TYPE_QUEUED 
   global DB_STATUS_TYPE_EXPIRED

   DB_SCRUM_TYPE_IELTS        = Scrum.objects.get(name = 'ielts')
   DB_SCRUM_TYPE_TOEFL        = Scrum.objects.get(name = 'toefl')
   DB_SCRUM_TYPE_POSTGRAD     = Scrum.objects.get(name = 'postgrad')

   DB_SCRUM_TYPES['ielts']    = DB_SCRUM_TYPE_IELTS
   DB_SCRUM_TYPES['toefl']    = DB_SCRUM_TYPE_TOEFL
   DB_SCRUM_TYPES['postgrad'] = DB_SCRUM_TYPE_POSTGRAD

   DB_STATUS_TYPE_EXPIRED = ApplicationStatus.objects.get(name = 'expired') 
   DB_STATUS_TYPE_QUEUED  = ApplicationStatus.objects.get(name = 'queued') 
   DB_STATUS_TYPE_ACTIVE  = ApplicationStatus.objects.get(name = 'active')

   DB_STATUS_TYPES['queued']  = DB_STATUS_TYPE_QUEUED
   DB_STATUS_TYPES['active']  = DB_STATUS_TYPE_ACTIVE
   DB_STATUS_TYPES['expired'] = DB_STATUS_TYPE_EXPIRED

   DB_APP_TYPE_IELTS     = Scrum.objects.get(name = 'ielts')
   DB_APP_TYPE_TOEFL     = Scrum.objects.get(name = 'toefl')
   DB_APP_TYPE_POSTGRAD  = Scrum.objects.get(name = 'postgrad')

   DB_APP_TYPES['ielts']    = DB_APP_TYPE_IELTS
   DB_APP_TYPES['toefl']    = DB_APP_TYPE_TOEFL
   DB_APP_TYPES['postgrad'] = DB_APP_TYPE_POSTGRAD

   token_generator = TokenGenerator()

   print('>> dev init completed <<')

dev_init()

