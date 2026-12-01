# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

# une autre methode message (najem nsta3melha barcha marat) // validateurs reutilisables
phone_validator=RegexValidator(
    regex=r'^\d{8}$',
    message="le numero de telephone doit contenir exactement 8 chiffres"
)

national_id_validator=RegexValidator(
    regex=r'^\d{8}$',
    message="le CIN invalide"
)

def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("la date doit etre anterieure a la date de jour")

class User(AbstractUser):
    pass

class Speciality(models.Model):
    name=models.CharField()
    class Meta:
        verbose_name="Specialite"
        verbose_name_plural="Specialites"
        ordering=['name']

    def __str__(self):
        return self.name
    
class Doctor(User):
    license_nummber=models.CharField("Numero d'inscription d'ordre",max_length=6,unique=True,
                    validators=[MinLengthValidator(6,message="Le numero d'inscription doit contenir exactement 6 caracteres")])
    class Meta:
            verbose_name="medecin"
            verbose_name_plural="medecins"
            ordering=['license_nummber']
    
    def __str__(self):
        return f"Dr {self.first_name} {self.last_name}"

    specialities=models.ManyToManyField(Speciality,related_name='doctors',blank=True)


class patient(User):
    national_id=models.CharField(max_length=8, unique=True,validators=[])

    phone=models.CharField(max_length=8, unique=True,validators=[])

    #Methode_1
    #birth_date=models.DateField(validators=[])

    #Methode_2
    birth_date=models.CharField()
    def clean(self):
        super().clean()
        if self.birth_date and self.birth_date >= timezone.localdate():
            raise ValidationError("la date doit etre anterieur a la date de brith")

    class Meta:
        verbose_name="patient"
        verbose_name_plural="patient"
        
    def __str__(self):
        return f"Mr/Mme {self.first_name} {self.last_name}"
    

