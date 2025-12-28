from django import forms
import datetime  
from .models import Feedback, Patient, Receptionist, Doctor, User, Appointment



# from django.contrib.auth.forms import UserCreationForm

class FeedBackForm(forms.ModelForm):
	class Meta:
		model = Feedback
		exclude = []


class DoctorSignUpForm(forms.ModelForm):
	password = forms.CharField(widget=forms.PasswordInput)
	class Meta:
		model = User
		fields=['username','email','password']
		def save(self, commit=True):
			user = super().save(commit=False)
			user.is_doctor=True
			if commit:
				user.save()
			return user


class ReceptionistSignUpForm(forms.ModelForm):
	password = forms.CharField(widget=forms.PasswordInput)
	class Meta:
		model =User
		fields=['username','email','password']
		def save(self,commit=True):
			user=super().save(commit=False)
			user.is_receptionist=True
			if commit:
				user.save()
			return user


class PatientSignUpForm(forms.ModelForm):
	password = forms.CharField(widget=forms.PasswordInput)
	class Meta:
		model =User
		fields=['username','email','password']
		def save(self,commit=True):
			user=super().save(commit=False)
			user.is_patient=True
			if commit:
				user.save()
			return user


class DoctorForm(forms.ModelForm):
	class Meta:
		model = Doctor
		fields =['first_name','last_name','city','phone','address','speciality','details','experience','gender']


class ReceptionistForm(forms.ModelForm):
	class Meta:
		model = Receptionist
		fields =['first_name','last_name','city','phone','address','gender']


class PatientForm(forms.ModelForm):
	class Meta:
		model = Patient
		fields =['first_name','last_name','city','phone','address','description','gender']


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = "__all__"

    def clean_date(self):
        appointment_date = self.cleaned_data.get('date')
        today = datetime.date.today()

        # ❌ block only past dates
        if appointment_date < today:
            raise forms.ValidationError("Past dates are not allowed.")

        # ✅ today is allowed
        return appointment_date

