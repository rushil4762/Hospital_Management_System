from django.contrib import admin
from .models import (Doctor, Feedback,Receptionist,Patient,Appointment)
from django.http import HttpResponse
from django.utils.html import format_html
from django.urls import reverse
import numpy as np
import pandas as pd
import csv, decimal
import io
from django.http import FileResponse
from reportlab.pdfgen import canvas

admin.site.site_header =  "AIMS Hospital Admin Panel"
admin.site.site_title =  "AIMS Hospital Admin Panel"


class DoctorAdmin(admin.ModelAdmin):
    list_display = ['first_name','last_name','speciality','experience']

admin.site.register(Doctor,DoctorAdmin)



class ReceptionistAdmin(admin.ModelAdmin):
    list_display = ['first_name','last_name','gender','phone']

admin.site.register(Receptionist,ReceptionistAdmin)
def receptionistadmin(modeladmin, request, queryset):

  response = HttpResponse(content_type='text/csv')
  response['content-Dispositions'] = 'attachment; filename="books.csv"'
  writer = csv.writer(response)
  writer.writerow(['first_name','last_name','gender','phone'])
  products = queryset.values_list('first_name','last_name','gender','phone')
  for p in products:
     writer.writerow(p)
  return response
receptionistadmin.short_description = "Export Products to CAV"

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

