# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

class Status(models.TextChoices):
    PENDING='PENDING','En attente'
    CONFIRMED='CONFIRMED','confirme'
    CANCELLED='CANCELLED','annule'

class Appointment(models.Model):
    reason=models.TextField()
    prescription=models.TextField(blank=True,
                            upload_to='prescriptions/',
                            validators=[FileExtensionValidator(allowed_extensions=['pdf'])])

    status=models.CharField(choices=Status.choices,default=Status.PENDING)
    duration_minutes=models.PositiveIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    patient=models.ForeignKey(
        'accountapp.patient',
        on_delete=models.CASCADE,
        related_name='Appointment'
    )
    doctor=models.ForeignKey(
        'accountapp.Doctor',
        on_delete=models.CASCADE,
        related_name='Appointment'
    )

    class Meta:
        verbose_name="Rendez-vous"
        verbose_name_plural="Rendez-vous"



