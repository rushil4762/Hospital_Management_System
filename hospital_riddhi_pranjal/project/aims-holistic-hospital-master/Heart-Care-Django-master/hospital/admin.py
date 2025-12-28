from django.contrib import admin
from .models import (Doctor, Feedback,Receptionist,Patient,Appointment)

admin.site.site_header =  "AIMS Hospital Admin Panel"
admin.site.site_title =  "AIMS Hospital Admin Panel"


class DoctorAdmin(admin.ModelAdmin):
    list_display = ['first_name','last_name','speciality','experience']

admin.site.register(Doctor,DoctorAdmin)


class ReceptionistAdmin(admin.ModelAdmin):
    list_display = ['first_name','last_name','gender','phone']

admin.site.register(Receptionist,ReceptionistAdmin)


class PatientAdmin(admin.ModelAdmin):
    list_display = ['first_name','last_name','gender','phone']

admin.site.register(Patient,PatientAdmin)


class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user_name', 'date', 'happy',)

    class Meta:
        model = Feedback

admin.site.register(Feedback, FeedbackAdmin)


# @admin.register(Appointment)
class AppoinmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'doctor', 'date', 'time']
    date_hierarchy = ('date')
    list_filter = ['date', 'doctor', ]
    list_per_page = 20
    search_fields = ['doctor', 'name', ]


admin.site.register(Appointment, AppoinmentAdmin)

