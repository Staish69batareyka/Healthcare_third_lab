from django.db import models


class Doctor(models.Model):
    name = models.CharField(max_length=100)
    speciality = models.CharField(max_length=100)
from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    contact_info = models.CharField(max_length=225)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='patients')
