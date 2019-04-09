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

from web.webmodels.MyUser               import MyUser
from django.contrib.auth.views          import LoginView
from django.contrib.auth.views          import LogoutView

from django.utils.http                  import urlsafe_base64_encode
from django.utils.http                  import urlsafe_base64_decode
from django.http                        import HttpResponseRedirect

def user_is_not_verified(user):
   if user.is_verified is not True:
      return True 
   return False 

class MyLoginView(LoginView):

   def form_valid(self, form):

      """Security check complete. Log the user in."""
      user = form.get_user() 
      if user.is_verified:
         login(self.request, user)
         return HttpResponseRedirect(self.get_success_url())
      return redirect('/web/accounts/activation/pending/') 

class MyLogoutView(LogoutView):
   pass

# Registration page
def signup(request):

   if request.method == 'POST':
      form = UserCreationForm(request.POST)
      print(form.errors)
      if form.is_valid():
         form.save()
         username = form.cleaned_data.get('email')
         raw_password = form.cleaned_data.get('password1')
         user = authenticate(username=username, password=raw_password)

         # Send out activation email
         from web.urls import TOKEN_GENERATOR
         subject = 'Education Without Walls - Activate your account'
         body = render_to_string('accounts/account_activation_email.html', {
                'user'  : user,
                'domain': get_current_site(request).domain,
                'token' : TOKEN_GENERATOR.make_token(user),
                'uid'   : urlsafe_base64_encode(force_bytes(user.pk)).decode(),
            }
         )
         email = EmailMessage(subject, body, to=[user.email])
         email.send()

         login(request, user)
         return redirect('/web/accounts/activation/pending/') 
   else: 
      # Treat rest of request as GET
      form = UserCreationForm()

   return render(request, 'accounts/signup.html', {'form': form})

def activate(request, uidb64, token):

   try:
      uid = urlsafe_base64_decode(uidb64).decode()
      user = MyUser.objects.get(pk=uid)
   except(TypeError, ValueError, OverflowError, User.DoesNotExist):
      user = None 

   from web.urls import TOKEN_GENERATOR
   if user is not None and TOKEN_GENERATOR.check_token(user, token):
      _form = UserCreationForm(instance = user)
      _form.activate(True)
      return render(request, 'accounts/account_activation_done.html') 

   return render(request, 'accounts/account_activation_invalid.html') 

@login_required 
@user_passes_test(user_is_not_verified, login_url='web:dashboard', redirect_field_name=None) 
def pending(request): 

   user = request.user
   if request.method == 'POST': # This needs to be revised!
      print('Hello?!')
      # Send out activation email
      from web.urls import TOKEN_GENERATOR
      subject = 'Education Without Walls - Activate your account'
      body = render_to_string('accounts/account_activation_email.html', {
         'user'  : user,
         'domain': get_current_site(request).domain,
         'token' : TOKEN_GENERATOR.make_token(user),
         'uid'   : urlsafe_base64_encode(force_bytes(user.pk)).decode(),
         }
      )
      email = EmailMessage(subject, body, to=[user.email])
      email.send()
         
   return render(request, 'accounts/account_activation_pending.html') 

