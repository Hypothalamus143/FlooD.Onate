from django.db import models
from django.db.models import F, Q
from django.db.models.functions import Now
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.utils import timezone
# Create your models here.
class User(AbstractUser):
    email = models.CharField(max_length=50, unique=True, null=False)
    contact_number = PhoneNumberField(unique=True)
    birth_date = models.DateField(null=False)
    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(birth_date__lte=(Now())),
                name="birth_date_not_in_future"
            )
        ]
    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    REQUIRED_FIELDS = ["email", "contact_number", "birth_date"]