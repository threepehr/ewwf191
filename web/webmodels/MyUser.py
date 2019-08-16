from django.db                      import models
from django.shortcuts               import render
from django.dispatch                import receiver
from django.core.mail               import EmailMessage
from django.template.loader         import render_to_string
from django.contrib.sites.shortcuts import get_current_site
from web.webmodels.University       import PresentUniversity
from django.utils.translation       import gettext_lazy as _
from django.utils.http              import urlsafe_base64_encode
from django.utils.encoding          import force_bytes, force_text
from django.contrib.auth.models     import BaseUserManager, AbstractBaseUser
from django.core.validators         import MinValueValidator, MaxValueValidator

class Country(models.Model):

   name    = models.CharField(max_length = 100, default = '')
   region  = models.DecimalField(max_digits = 1, decimal_places = 0, default = 1)

   def __str__(self):
      return self.name 

class Province(models.Model):

   name    = models.CharField(max_length = 100, default = '')
   region  = models.DecimalField(max_digits = 1, decimal_places = 0, default = 1)
   weight0 = models.DecimalField(max_digits = 4, decimal_places = 2, default = 1.00)
   weight1 = models.DecimalField(max_digits = 4, decimal_places = 2, default = 1.00)
   weight2 = models.DecimalField(max_digits = 4, decimal_places = 2, default = 1.00)

   def __str__(self):
      return self.name 

class Gender(models.Model):

   name    = models.CharField(max_length = 10, null = True)

   def __str__(self):
      return self.name 

class MyUserManager(BaseUserManager):

   def create_user(self, email, password=None):
      """
      Creates and saves a User with the given email and password.
      """
      if not email:
         raise ValueError('Users must have an email address')

      user = self.model(
         email=self.normalize_email(email),
      )

      user.set_password(password)
      user.save(using=self._db)
      return user

   def create_superuser(self, email, password):
      """
      Creates and saves a superuser with the given email and password.
      """
      user = self.create_user(
         email,
         password=password,
      )
      user.is_admin = True
      user.save(using=self._db)
      return user

class MyUser(AbstractBaseUser):

   is_active     = models.BooleanField(default=True)
   is_admin      = models.BooleanField(default=False)
   is_verified   = models.BooleanField(default=False)
   first_name    = models.CharField(_('first name'), max_length=30,  blank=True)
   last_name     = models.CharField(_('last name'),  max_length=150, blank=True)
   date_of_birth = models.DateField(_('Date of Birth (YYYY-MM-DD)'), blank=True, null=True)

   university    = models.ForeignKey(PresentUniversity, on_delete=models.SET_NULL, null=True, 
                   verbose_name='Current University', blank=True)

   gpa           = models.DecimalField(max_digits = 3, decimal_places = 2, verbose_name = 'GPA (Out of 4)', 
                   validators=[MinValueValidator(3), MaxValueValidator(4)], blank = True, null=True) 

   email         = models.EmailField(verbose_name='email address', max_length=255, unique=True,)
   updated_on    = models.DateTimeField(auto_now = True)
   created_on    = models.DateTimeField(auto_now_add = True)

   last_email_timestamp = models.IntegerField(blank = True, null = True)

   objects = MyUserManager()

   USERNAME_FIELD  = 'email'
   REQUIRED_FIELDS = [] 

   def __str__(self):
      return self.email

   def has_perm(self, perm, obj=None):
      "Does the user have a specific permission?"
      # Simplest possible answer: All admins do
      return self.is_admin

   def has_module_perms(self, app_label):
      "Does the user have permissions to view the app `app_label`?"
      # Simplest possible answer: All admins do
      return self.is_admin

   @property
   def is_staff(self):
      "Is the user a member of staff?"
      # Simplest possible answer: All admins are staff
      return self.is_admin

   def activate(self):
      self.is_verified = True
      self.save()

   def update_timestamp(self):
      import time
      self.last_email_timestampt = int(time.time())
      self.save()

   def send_activation_email(self, request):
      
      from web.urls import token_generator

      subject = 'Education Without Walls - Activate your account'
      body = render_to_string('accounts/activation_email.html', {
         'user'  : self,
         'domain': get_current_site(request).domain,
         'token' : token_generator.make_token(self),
         'uid'   : urlsafe_base64_encode(force_bytes(self.pk)).decode(),
         }
      )
      email = EmailMessage(subject=subject, body=body, to=[str(self.email),])
      email.send()

      self.update_timestamp()
