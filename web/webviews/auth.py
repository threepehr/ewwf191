from django.http                        import HttpResponse
from django.core.mail                   import EmailMessage
from django.contrib.auth.decorators     import login_required
from django.contrib.auth.decorators     import user_passes_test
from django.template.loader             import render_to_string
from django.shortcuts                   import render, redirect
from django.contrib.sites.shortcuts     import get_current_site
from django.contrib.auth                import login, authenticate
from web.webforms.MyUserForms           import UserCreationForm 
from django.utils.encoding              import force_bytes, force_text
from django.contrib.auth                import login, authenticate
from web.webforms.MyUserForms           import MyPasswordResetForm 

from web.webmodels.MyUser               import MyUser
from django.contrib.auth.views          import LoginView
from django.contrib.auth.views          import LogoutView
from django.contrib.auth.views          import PasswordResetView

from django.utils.http                  import urlsafe_base64_encode
from django.utils.http                  import urlsafe_base64_decode
from django.http                        import HttpResponseRedirect

import time

def send_activation_email(request, user):
 
   from web.urls import token_generator
   
   subject = 'Education Without Walls - Activate your account'
   body = render_to_string('accounts/account_activation_email.html', {
         'user'  : user,
         'domain': get_current_site(request).domain,
         'token' : token_generator.make_token(user),
         'uid'   : urlsafe_base64_encode(force_bytes(user.pk)).decode(),
      }
   )

   email = EmailMessage(subject, body, to=[user.email])
   email.send()

class MyLoginView(LoginView):

   def form_valid(self, form):

      """Security check complete. Log the user in."""
      user = form.get_user() 
      if user.is_verified:
         # This is the only place to login the users        
         login(self.request, user) 
         return HttpResponseRedirect(self.get_success_url())

      send_activation_email(self.request, user)
      return redirect('/web/accounts/activation/pending/' + str(int(time.time()) - 1500000000) + '/') 

def sign_up(request):

   if request.method == 'POST':
      form = UserCreationForm(request.POST)
      if form.is_valid():
         form.save()
         username = form.cleaned_data.get('email')
         raw_password = form.cleaned_data.get('password1')
         user = authenticate(username=username, password=raw_password)
         # Send out activation email
         send_activation_email(request, user)
         return redirect('/web/accounts/activation/pending/') 
      print(form.errors) 
   else: 
      # Treat everything else as GET request
      form = UserCreationForm()

   return render(request, 'accounts/signup.html', {'form': form})

def activate(request, uidb64, token):

   try:
      uid = urlsafe_base64_decode(uidb64).decode()
      user = MyUser.objects.get(pk=uid)
   except(TypeError, ValueError, OverflowError, User.DoesNotExist):
      user = None 

   from web.urls import token_generator
   if user is not None and token_generator.check_token(user, token):
      _form = UserCreationForm(instance = user)
      _form.activate(True)
      return render(request, 'accounts/account_activation_done.html') 

   return render(request, 'accounts/account_activation_invalid.html') 

def pending(request, epoch): 
   curr = int(time.time())
   if curr > int(epoch) + 1500000000 + 5:
      return redirect('/web/accounts/signin/')
   return render(request, 'accounts/account_activation_pending.html') 

class MyLogoutView(LogoutView):
   pass

class MyPasswordResetView(PasswordResetView):
   form_class = MyPasswordResetForm

