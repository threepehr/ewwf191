from django.db                    import models
from django.dispatch              import receiver
from web.webmodels.University     import PresentUniversity
from django.contrib.auth.models   import BaseUserManager, AbstractBaseUser
from django.core.validators       import MinValueValidator, MaxValueValidator
from django.utils.translation     import gettext_lazy as _

class MyUserManager(BaseUserManager):

    def create_user(self, email, date_of_birth, password=None):
        """
        Creates and saves a User with the given email, date of
        birth and password.
        """
        if not email:
            raise ValueError('Users must have an email address')

        user = self.model(
            email=self.normalize_email(email),
            date_of_birth=date_of_birth,
        )

        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, date_of_birth, password):
        """
        Creates and saves a superuser with the given email, date of
        birth and password.
        """
        user = self.create_user(
            email,
            password=password,
            date_of_birth=date_of_birth,
        )
        user.is_admin = True
        user.save(using=self._db)
        return user

class MyUser(AbstractBaseUser):

    email = models.EmailField(
        verbose_name='email address',
        max_length=255,
        unique=True,
    )

    date_of_birth = models.DateField(_('Date of Birth (YYYY-MM-DD)'))

    first_name = models.CharField(_('first name'), max_length=30, blank=True)
    last_name = models.CharField(_('last name'), max_length=150, blank=True)

    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)

    university  = models.ForeignKey(PresentUniversity, on_delete=models.SET_NULL, null = True, 
                     verbose_name = 'Current University', default = None) # Many-to-One relationship
    gpa         = models.DecimalField(max_digits = 3, decimal_places = 2, verbose_name = 'GPA (Out of 4)', 
                     validators=[MinValueValidator(3), MaxValueValidator(4)], default = 3)
    is_verified = models.BooleanField(null = True, default = False)

    objects = MyUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'date_of_birth']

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

