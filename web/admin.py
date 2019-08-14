from django         import forms 
from django.contrib import admin

from web.webmodels.MyUser     import MyUser

from web.webmodels.Scrum      import Scrum 
from web.webmodels.MyUser     import Country
from web.webmodels.Language   import TestType
from web.webmodels.University import PresentUniversity 
from web.webmodels.University import ProspectUniversity 

from web.webmodels.Application  import Application
from web.webmodels.Application  import ApplicationStatus

from web.webmodels.Language           import LanguageTestResult 
from web.webmodels.Language           import LanguageTestRequirement 

from django.contrib.auth.models import Group
from django.contrib.auth.admin  import UserAdmin as BaseUserAdmin

from web.webforms.MyUserForms   import UserChangeForm
from web.webforms.MyUserForms   import UserCreationForm

admin.site.register(Scrum)
admin.site.register(Country)
admin.site.register(TestType)
admin.site.register(PresentUniversity)
admin.site.register(ApplicationStatus)

class LanguageTestRequirementInline(admin.TabularInline):
   model = LanguageTestRequirement

@admin.register(ProspectUniversity)
class ProspectUniversityAdmin(admin.ModelAdmin):

   fields = ('name', 'rank', 'domain', 'fee', 'gpa') 
   inlines = (LanguageTestRequirementInline,) 

class ApplicationInline(admin.TabularInline): 
   model = Application 

class LanguageTestResultInline(admin.TabularInline):
   model = LanguageTestResult 

@admin.register(MyUser)
class UserAdmin(BaseUserAdmin):

    # The forms to add and change user instances
    form = UserChangeForm
    add_form = UserCreationForm

    # The fields to be used in displaying the User model.
    # These override the definitions on the base UserAdmin
    # that reference specific fields on auth.User.
    list_display = ('email', 'date_of_birth', 'is_admin', 'is_verified')
    list_filter = ('is_admin',)
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'date_of_birth', 'gpa')}),
        ('Permissions', {'fields': ('is_admin', 'is_verified')}),
    )
    # add_fieldsets is not a standard ModelAdmin attribute. UserAdmin
    # overrides get_fieldsets to use this attribute when creating a user.
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'date_of_birth', 'password1', 'password2')}
        ),
    )
    search_fields = ('email',)
    ordering = ('email',)
    filter_horizontal = ()

    inlines = (LanguageTestResultInline, ApplicationInline,) 

#class DevUserAdmin(admin.ModelAdmin):

#   fields = ('is_active', 'is_staff', 'is_verified', 'first_name', 'last_name', 'email', 'birth_date', 
#      'university', 'gpa',) 


