from django.shortcuts                   import render, redirect
from django.contrib.auth                import login, authenticate
from web.webforms.MyUserForms           import UserCreationForm 
from django.contrib.auth                import login, authenticate

from web.webmodels.MyUser               import MyUser
from django.contrib.auth.views          import LoginView
from django.contrib.auth.views          import LogoutView
from django.contrib.auth.views          import PasswordResetView

from django.utils.http                  import urlsafe_base64_encode
from django.utils.http                  import urlsafe_base64_decode

def signup(request):

   if request.method == 'POST':

      form = UserCreationForm(request.POST)
      if form.is_valid():

         form.save()
         username = form.cleaned_data.get('email')
         raw_password = form.cleaned_data.get('password1')

         user = authenticate(username=username, password=raw_password)
         user.send_activation_email() 
         login(request, user)
         return redirect('/web/accounts/dashboard/') 

      print('Sign up form errors:', form.errors) 
   else: 
      # Treat everything else as GET request
      form = UserCreationForm()

   return render(request, 'accounts/signup.html', {'form': form})

def activate(request, uidb64, token):

   from web.urls import token_generator

   try:
      uid = urlsafe_base64_decode(uidb64).decode()
      user = MyUser.objects.get(pk=uid)
   except(TypeError, ValueError, OverflowError, User.DoesNotExist):
      user = None 

   if user is not None and token_generator.check_token(user, token):
      user.activate()
      return render(request, 'accounts/activation_done.html')

   return render(request, 'accounts/activation_invalid.html')
