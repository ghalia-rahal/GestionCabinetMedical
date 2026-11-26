from django.db import models

from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone



phone_validator = RegexValidator(
    regex=r'^\d{8}$',
    message='Le numéro de téléphone doit contenir exactement 8 chiffres.'
)
national_id_validator = RegexValidator(
    regex=r'^\d{8}$',
    message='Le CIN doit contenir exactement 8 chiffres.'
)



def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError('La date de naissance doit être antérieure à aujourd\'hui.')



    

class User(AbstractUser):
    pass



class Specialty(models.Model):
    name = models.CharField(max_length=100)



class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)]
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    specialties = models.ManyToManyField(Specialty)



class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[national_id_validator]
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    birth_date = models.DateField(validators=[validate_past_date])    