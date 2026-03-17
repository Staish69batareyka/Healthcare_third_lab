from django.db import models
from datetime import datetime


class Doctor(models.Model):
    name = models.CharField(max_length=100)
    speciality = models.CharField(max_length=100)


class Treatment(models.Model):
    treatment_name = models.CharField(max_length=100)


class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    contact_info = models.CharField(max_length=225)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='patients')
    # treatments = models.ManyToManyField(Treatment)

class MedicalRecord(models.Model):
    record_details = models.CharField()
    patient = models.OneToOneField(Patient, on_delete=models.CASCADE)

class PatientTreatment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='name')
    treatment = models.ForeignKey(Treatment, on_delete=models.CASCADE, related_name='treatment')
    date_started = datetime.now()
    note = models.CharField()



