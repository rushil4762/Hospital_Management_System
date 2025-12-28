from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.utils import timezone
from django.db.models.signals import post_save
import os

class User(AbstractUser):
    is_doctor   = models.BooleanField(default=False)
    is_patient = models.BooleanField(default=False)
    is_receptionist = models.BooleanField(default=False)
    id = models.BigAutoField(primary_key=True)


class Doctor(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=20,blank=False)
    last_name = models.CharField(max_length=20,blank=False)
    city = models.CharField(max_length=40,blank=False)
    phone = models.CharField(max_length=10,blank=False)
    address = models.CharField(max_length=100,blank=False)
    speciality = models.CharField(max_length=120)
    details = models.TextField()
    experience = models.IntegerField()
    id = models.BigAutoField(primary_key=True)

    # d_photo      = models.FileField(blank=True)

    DOCTOR_GENDER_MALE    = "Male"
    DOCTOR_GENDER_FEMALE   = "Female"
    DOCTOR_GENDER_CHOICES =(
            (DOCTOR_GENDER_MALE,DOCTOR_GENDER_MALE),
            (DOCTOR_GENDER_FEMALE,DOCTOR_GENDER_FEMALE)
        )
    gender = models.CharField(max_length=50,choices=DOCTOR_GENDER_CHOICES,default=DOCTOR_GENDER_MALE)


    def __str__(self):
        return self.first_name


class Receptionist(models.Model):
    user        = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    first_name      = models.CharField(max_length=20,blank=False)
    last_name      = models.CharField(max_length=20,blank=False)
    city        = models.CharField(max_length=40,blank=False)
    phone       = models.CharField(max_length=10,blank=False)
    address     = models.CharField(max_length=100,blank=False)
    id = models.BigAutoField(primary_key=True)

    # r_photo      = models.FileField(blank=False)

    RECEPTIONIST_GENDER_MALE    = "Male"
    RECEPTIONIST_GENDER_FEMALE   = "Female"
    RECEPTIONIST_GENDER_CHOICES =(
            (RECEPTIONIST_GENDER_MALE,RECEPTIONIST_GENDER_MALE),
            (RECEPTIONIST_GENDER_FEMALE,RECEPTIONIST_GENDER_FEMALE)
        )
    gender = models.CharField(max_length=50,choices=RECEPTIONIST_GENDER_CHOICES,default=RECEPTIONIST_GENDER_FEMALE,blank=False)

    def __str__(self):
        return self.first_name



class Patient(models.Model):
    user        = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    first_name      = models.CharField(max_length=20,blank=False)
    last_name      = models.CharField(max_length=20,blank=False)
    city        = models.CharField(max_length=40,blank=False)
    phone       = models.CharField(max_length=10,blank=False)
    address     = models.CharField(max_length=100,blank=False)
    description = models.TextField()
    id = models.BigAutoField(primary_key=True)

    # p_photo      = models.FileField(blank=False)

    GENDER_MALE    = "Male"
    GENDER_FEMALE   = "Female"
    GENDER_CHOICES =(
            (GENDER_MALE,GENDER_MALE),
            (GENDER_FEMALE,GENDER_FEMALE)
        )
    gender = models.CharField(max_length=50,choices=GENDER_CHOICES,default=GENDER_MALE,blank=False)

    def __str__(self):
        return self.first_name


class Feedback(models.Model):
    user_name = models.CharField(max_length=120)
    email = models.EmailField()
    details = models.TextField()
    happy = models.BooleanField()
    date = models.DateField(auto_now_add=True)
    id = models.BigAutoField(primary_key=True)


    def __str__(self):
        return self.user_name


class Appointment(models.Model):
    time_choices = (
        ('morning', "Morning"),
        ('evening', "Evening")
    )

    patient_id = models.IntegerField(max_length=12, default=None)
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    doctor = models.ForeignKey(
        Doctor, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateField(default=timezone.now)
    time = models.CharField(choices=time_choices, max_length=10)
    note = models.TextField(blank=True, null=True)
    id = models.BigAutoField(primary_key=True)
    patient_id = models.IntegerField()



    def __str__(self):
        return f"{self.name}-{self.doctor.first_name}"