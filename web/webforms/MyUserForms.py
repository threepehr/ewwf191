from django                    import forms 
from web.webmodels.MyUser      import MyUser
from django.utils.translation  import gettext as _
from django.contrib.auth.forms import ReadOnlyPasswordHashField, PasswordResetForm

class UserCreationForm(forms.ModelForm):

   """A form for creating new users. Includes all the required
   fields, plus a repeated password."""
   password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
   password2 = forms.CharField(label='Password confirmation', widget=forms.PasswordInput)

   class Meta:
      model = MyUser
      fields = ('email', 'date_of_birth', 'first_name', 'last_name')

   def clean_password2(self):
      # Check that the two password entries match
      password1 = self.cleaned_data.get("password1")
      password2 = self.cleaned_data.get("password2")
      if password1 and password2 and password1 != password2:
         raise forms.ValidationError("Passwords don't match")
      return password2

   def save(self, commit=True):
      # Save the provided password in hashed format
      user = super().save(commit=False)
      user.set_password(self.cleaned_data["password1"])
      if commit:
         user.save()
      return user

   def activate(self, is_verified = False):
      # user = super(MyUserInfoForm, self).save(commit = False)
      user = super().save(commit=False)
      user.is_verified = is_verified 
      user.save()
      return user

class UserChangeForm(forms.ModelForm):

   """A form for updating users. Includes all the fields on
   the user, but replaces the password field with admin's
   password hash display field.
   """
   class Meta:
      model = MyUser
      fields = ('date_of_birth', 'first_name', 'last_name', 'gpa')

   def save(self, commit=True):
      user = super().save(commit=False)
      user.first_name = self.cleaned_data['first_name']
      user.last_name = self.cleaned_data['last_name']
      user.date_on_birth = self.cleaned_data['date_of_birth']
      user.gpa = self.cleaned_data['gpa']
      if commit:
         user.save()
      return user

class MyPasswordResetForm(PasswordResetForm): 

   email = forms.EmailField(label=_("Email"), max_length=254)
   date_of_birth = forms.DateField()

   # TODO: Overwrite the clean method!
   # Currently, I get the date_of_birth, but don't
   # check it's value!






