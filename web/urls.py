from django.utils               import six
from django.contrib             import admin
from django.views.generic       import TemplateView
from django.urls                import include, path, reverse_lazy

from web.webmodels.Scrum        import Scrum 
from web.webmodels.Application  import Application, ApplicationStatus

from web.webviews.index         import index
from web.webviews.scrumboard    import scrumboard
from web.webviews.signup        import signup, activate
from web.webviews.contributions import contributions_view
from web.webviews.dashboard     import activation_resend_view, dashboard

from django.contrib.auth.views  import PasswordResetView
from django.contrib.auth.views  import PasswordChangeView
from django.contrib.auth.views  import LoginView, LogoutView 
from django.contrib.auth.views  import PasswordResetDoneView
from django.contrib.auth.views  import PasswordChangeDoneView
from django.contrib.auth.views  import PasswordResetConfirmView
from django.contrib.auth.views  import PasswordResetCompleteView
from django.contrib.auth.tokens import PasswordResetTokenGenerator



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

   path('index/',                index,                                                   name='index'),
   path('org/faq/',              TemplateView.as_view(template_name='faq.html'),          name='faq'),
   path('org/about/',            TemplateView.as_view(template_name='about.html'),        name='about'),
   path('org/donate/',           TemplateView.as_view(template_name='donate.html'),       name='donate'),
   path('org/get-involved/',     TemplateView.as_view(template_name='get-involved.html'), name='get-involved'),

   path('accounts/signup/',                    signup, name='signup'),
   path('accounts/dashboard/',                 dashboard, name='dashboard'),
   path('accounts/scrumboard/',                scrumboard, name='scrumboard'),
   path('accounts/activate/<uidb64>/<token>/', activate, name='activate'),

   path('accounts/signout/', LogoutView.as_view(), name='signout'),
   path('accounts/signin/',  LoginView.as_view(template_name='accounts/signin.html', redirect_field_name = 'dashboard'),  name='signin'),

   path('accounts/password_change/',         PasswordChangeView.as_view(template_name='accounts/password_change_form.html', 
                                                success_url=reverse_lazy('web:password_change_done')),                                   name='password_change'),
   path('accounts/password_change/done/',    PasswordChangeDoneView.as_view(template_name='accounts/password_change_done.html'),         name='password_change_done'),
   path('accounts/password_reset/done/',     PasswordResetDoneView.as_view(template_name='accounts/password_reset_done.html'),           name='password_reset_done'),
   path('accounts/password_reset/',          PasswordResetView.as_view(template_name='accounts/password_reset_form.html',
                                                email_template_name='accounts/password_reset_email.html',
                                                success_url=reverse_lazy('web:password_reset_done')),                                    name='password_reset'),
   path('accounts/reset/<uidb64>/<token>/',  PasswordResetConfirmView.as_view(template_name='accounts/password_reset_confirm.html',
                                                success_url=reverse_lazy('web:password_reset_complete')),                                name='password_reset_confirm'),
   path('accounts/reset/done/',              PasswordResetCompleteView.as_view(template_name='accounts/password_reset_complete.html'),   name='password_reset_complete'),
   path('accounts/resend/done/',             activation_resend_view,                                                                     name='activation_resend_view'),
   path('accounts/contributions/',           contributions_view,                                                                         name='contributions_view'),

]

# handler404 = 'web.views.index.handler404'
# handler500 = 'web.views.index.handler500'

class TokenGenerator(PasswordResetTokenGenerator):
   def _make_hash_value(self, user, timestamp):
      return (
         six.text_type(user.pk) + six.text_type(timestamp) + six.text_type(user.is_active)
      )

def dev_init():

   from web.webmodels.Scrum        import Scrum 
   from web.webmodels.Application  import ApplicationStatus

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

