from .forms import DoctorSignUpForm, ReceptionistSignUpForm, DoctorForm, ReceptionistForm, PatientSignUpForm, PatientForm, AppointmentForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import User,Doctor,Receptionist,Patient,Appointment
from django.views.generic import View,ListView, DetailView, TemplateView
from .forms import FeedBackForm
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from django.urls import path
#from hospital.views import docteradmin  # Ensure you're importing from the correct location
#from .views import docteradmin
from django.http import HttpResponse
from reportlab.pdfgen import canvas
import csv
from django.template.loader import get_template
from xhtml2pdf import pisa
from django.http import HttpResponse
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from django.views import View
from .models import Doctor, Patient, Receptionist  # Import your Doctor model
from datetime import date





class HomeView(TemplateView):
    template_name = "hospital/index.html"

def docteradmin(modeladmin, request, queryset):
    response = HttpResponse(content_type='text/csv')
    response['content-Disposition'] = 'attachment; filename="books.csv"'
    writer = csv.writer(response)
    writer.writerow(['first_name', 'last_name','city','phone','address'])
    products = queryset.values_list('first_name', 'last_name','city','phone','address')
    for p in products:
        writer.writerow(p)
    return response

def patientadmin(modeladmin, request, queryset):
    response = HttpResponse(content_type='text/csv')
    response['content-Disposition'] = 'attachment; filename="books.csv"'
    writer = csv.writer(response)
    writer.writerow(['first_name', 'last_name'])
    products = queryset.values_list('first_name', 'last_name')
    for p in products:
        writer.writerow(p)
    return response

def appointmentadmin(modeladmin, request, queryset):
    response = HttpResponse(content_type='text/csv')
    response['content-Disposition'] = 'attachment; filename="books.csv"'
    writer = csv.writer(response)
    writer.writerow(['first_name', 'last_name'])
    products = queryset.values_list('first_name', 'last_name')
    for p in products:
        writer.writerow(p)
    return response

def receptionistadmin(modeladmin, request, queryset):
    response = HttpResponse(content_type='text/csv')
    response['content-Disposition'] = 'attachment; filename="books.csv"'
    writer = csv.writer(response)
    writer.writerow(['first_name', 'last_name', 'speciality', 'experience'])
    products = queryset.values_list('first_name', 'last_name', 'speciality', 'experience')
    for p in products:
        writer.writerow(p)
    return response

docteradmin.short_description = "Export Products to CAV"
   
def feedbackadmin(modeladmin, request, queryset):
    response = HttpResponse(content_type='text/csv')
    response['content-Disposition'] = 'attachment; filename="books.csv"'
    writer = csv.writer(response)
    writer.writerow(['first_name', 'last_name'])
    products = queryset.values_list('first_name')
    for p in products:
        writer.writerow(p)
    return response

class DoctorListView(ListView):
    template_name = 'hospital/team.html'
    queryset = Doctor.objects.all()
    paginate_by = 8

class ContactView(TemplateView):
    template_name = "hospital/contact.html"

class About(TemplateView):
    template_name = "hospital/about.html"


def feedback_form(request):
    if request.method == 'POST':
        form = FeedBackForm(request.POST)

        if form.is_valid():
            form.save()
        return render(request, 'hospital/thanks.html')
    else:
        form = FeedBackForm()
    return render(request, 'hospital/feedback_form.html', {'form': form})

class Report(TemplateView):
    template_name = "hospital/report.html"

class PaymentList(TemplateView):
    template_name = "hospital/paymentlist.html"

class PatientPaymentList(TemplateView):
    template_name = "hospital/patientpayment.html"
#################################### logout ###################
def Logout(request):
    if (request.user.is_doctor):
        logout(request)
        return redirect("dlogin")
    elif (request.user.is_patient):
        logout(request)
        return redirect("plogin")
    elif (request.user.is_receptionist):
        logout(request)
        return redirect("rlogin")

################## Doctor Start ###################################

def doctorRegister(request):
    form =DoctorSignUpForm(request.POST or None)
    if form.is_valid():
        user      = form.save(commit=False)
        username  = form.cleaned_data['username']
        password  = form.cleaned_data['password']
        user.is_doctor=True
        user.set_password(password)
        user.save()
        user = authenticate(username=username,password=password)
        if user is not None:
            if user.is_active:
                login(request,user)
                return redirect("dcreate")
    context ={
        'form':form
    }
    return render(request,'hospital/dsignup.html',context)

def doctorLogin(request):
    if request.method=="POST":
        username = request.POST['username']
        password = request.POST['password']
        user     = authenticate(username=username,password=password)
        if user is not None:
            if user.is_active and user.is_doctor:
                login(request,user)
                return redirect("dprofile")
            else:
                return render(request,'hospital/dlogin.html',{'error_message':'Your account disable or invalid credentials'})
        else:
            return render(request,'hospital/dlogin.html',{'error_message': 'Your account disable or invalid credentials'})
    return render(request,'hospital/dlogin.html')

def doctorProfile(request,pk=None):
    if pk:
        user = User.objects.get(pk=pk)
    else:
        user=request.user

    return render(request,'hospital/dprofile.html',{'user':user})

def createDoctor(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        instance = form.save(commit=False)
        instance.user = request.user
        instance.save()
        return redirect("dprofile")
    context={
    'form':form,
    'title':"Complete Your profile"
    }
    return render(request,'hospital/dprofile_form.html',context)

def updateDoctor(request,id):
    form     = DoctorForm(request.POST or None,instance=request.user.doctor)
    if form.is_valid():
        form.save()
        return redirect('dprofile')
    context={
    'form':form,
    'title':"Update Your profile"
    }
    return render(request,'hospital/dprofile_form.html',context)


class ReceptionistListView(ListView):
    template_name = 'hospital/receptionistlist.html'
    queryset = Receptionist.objects.all()


class PatientListView(ListView):
    template_name = 'hospital/patientlist.html'
    queryset = Patient.objects.all()



####################### Receptionist Start############################

def receptionistRegister(request):
    form =ReceptionistSignUpForm(request.POST or None)
    if form.is_valid():
        user      = form.save(commit=False)
        username  = form.cleaned_data['username']
        password  = form.cleaned_data['password']
        user.is_receptionist=True
        user.set_password(password)
        user.save()
        user = authenticate(username=username,password=password)
        if user is not None:
            if user.is_active:
                login(request,user)
                return redirect("rcreate")
    context ={
        'form':form
    }
    return render(request,'hospital/rsignup.html',context)

def receptionistLogin(request):
    if request.method=="POST":
        username = request.POST['username']
        password = request.POST['password']
        user     = authenticate(username=username,password=password)
        if user is not None:
            if user.is_active and user.is_receptionist:
                login(request,user)
                return redirect("rprofile")
            else:
                return render(request,'hospital/rlogin.html',{'error_message':'Your account disable or invalid credentials'})
        else:
            return render(request,'hospital/rlogin.html',{'error_message': 'Your account disable or invalid credentials'})
    return render(request,'hospital/rlogin.html')



def receptionistProfile(request,pk=None):
    if pk:
        user = User.objects.get(pk=pk)
    else:
        user=request.user

    return render(request,'hospital/rprofile.html',{'user':user})


def createReceptionist(request):
    form = ReceptionistForm(request.POST or None)
    if form.is_valid():
        instance = form.save(commit=False)
        instance.user = request.user
        instance.save()
        return redirect("rprofile")
    context={
    'form':form,
    'title':"Complete Your profile"
    }
    return render(request,'hospital/dprofile_form.html',context)


def updateReceptionist(request,id):
    form     = ReceptionistForm(request.POST or None,instance=request.user.receptionist)
    if form.is_valid():
        form.save()
        return redirect('rprofile')
    context={
    'form':form,
    'title':"Update Your profile"
    }
    return render(request,'hospital/dprofile_form.html',context)


####################### Patient Start############################


def patientRegister(request):
    form =PatientSignUpForm(request.POST or None)
    if form.is_valid():
        user      = form.save(commit=False)
        username  = form.cleaned_data['username']
        password  = form.cleaned_data['password']
        user.is_patient=True
        user.set_password(password)
        user.save()
        user = authenticate(username=username,password=password)
        if user is not None:
            if user.is_active:
                login(request,user)
                return redirect("pcreate")
    context ={
        'form':form
    }
    return render(request,'hospital/psignup.html',context)

def patientLogin(request):
    if request.method=="POST":
        username = request.POST['username']
        password = request.POST['password']
        user     = authenticate(username=username,password=password)
        if user is not None:
            if user.is_active and user.is_patient:
                login(request,user)
                return redirect("pprofile")
            else:
                return render(request,'hospital/plogin.html',{'error_message':'Your account disable or invalid credentials'})
        else:
            return render(request,'hospital/plogin.html',{'error_message': 'Your account disable or invalid credentials'})
    return render(request,'hospital/plogin.html')



def patientProfile(request,pk=None):
    if pk:
        user = User.objects.get(pk=pk)
    else:
        user=request.user

    return render(request,'hospital/pprofile.html',{'user':user})


def createPatient(request):
    form = PatientForm(request.POST or None)
    if form.is_valid():
        instance = form.save(commit=False)
        instance.user = request.user
        instance.save()
        return redirect("pprofile")
    context={
    'form':form,
    'title':"Complete Your profile"
    }
    return render(request,'hospital/dprofile_form.html',context)


def updatePatient(request,id):
    form     = PatientForm(request.POST or None,instance=request.user.patient)
    if form.is_valid():
        form.save()
        return redirect('pprofile')
    context={
    'form':form,
    'title':"Update Your profile"
    }
    return render(request,'hospital/dprofile_form.html',context)



######################### Appointment ################################

class AppointmentView(View):
    def get(self, request):
        context = {
            'doctors': Doctor.objects.all(),
            'form': AppointmentForm()
        }
        return render(request, "appointment/index.html", context)


def save_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            appointment = form.save(commit=False)

            doctor = appointment.doctor
            appointment_time = appointment.time

            # 🔴 BLOCK SAME TIME FOR SAME DOCTOR
            if Appointment.objects.filter(
                doctor=doctor,
                time=appointment_time
            ).exists():
                messages.error(
                    request,
                    "This doctor already has an appointment at this time."
                )
                return redirect('appointment')

            appointment.save()
            messages.success(request, "Appointment booked successfully.")
            return redirect('patient_appointment_list')

        messages.error(request, "Invalid form data.")
        return redirect('appointment')



class AppointmentListView(ListView):
    template_name = 'appointment/appointmentlist.html'
    queryset = Appointment.objects.all()


def patient_appointment_list(request):
    template_name = 'appointment/patient_appointmentlist.html'
    obj_list = Appointment.objects.raw("select * from hospital_appointment where patient_id in (select id from hospital_patient where user_id in(%s))", [request.user.id])
    context = {
        'object_list' : obj_list
    }
    return render(request, template_name, context)

class ReportView(View):
    def docteradmin(self, request):
        queryset = Doctor.objects.all()
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="doctors.pdf"'

        # Create a PDF document
        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []

        # Define table data and style
        list_display = ['first_name', 'last_name','city','phone','address','speciality','details']  # Example list_display
        table_data = [['First Name', 'Last Name','city','phone','address','speciality','details']]
        for obj in queryset:
            #table_data.append([doctor.first_name, doctor.last_name, doctor.specialization, doctor.phone])
            table_data.append([getattr(obj, field) for field in list_display])

        # Create the table
        table = Table(table_data)

        # Add style to the table
        style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black)])

        table.setStyle(style)

        # Add the table to the elements list
        elements.append(table)

        # Build the PDF document
        doc.build(elements)

        return response

    docteradmin.short_description = "Export Doctors to PDF"

class patientReportView(View):
    def patientadmin(self, request):
        queryset = patient.objects.all()
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="patient.pdf"'

        # Create a PDF document
        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []

        # Define table data and style
        list_display = ['first_name', 'last_name']  # Example list_display
        table_data = [['First Name', 'Last Name']]
        for obj in queryset:
            #table_data.append([doctor.first_name, doctor.last_name, doctor.specialization, doctor.phone])
            table_data.append([getattr(obj, field) for field in list_display])

        # Create the table
        table = Table(table_data)

        # Add style to the table
        style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black)])

        table.setStyle(style)

        # Add the table to the elements list
        elements.append(table)

        # Build the PDF document
        doc.build(elements)

        return response

    patientadmin.short_description = "Export patient to PDF"

class appointmentReportView(View):
    def appointmentadmin(self, request):
        queryset = Appointment.objects.all()
        response = HttpResponse(content_type='Appointment/pdf')
        response['Content-Disposition'] = 'attachment; filename="patient.pdf"'

        # Create a PDF document
        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []

        # Define table data and style
        list_display = ['first_name', 'last_name','description','date']  # Example list_display
        table_data = [['First Name', 'Last Name','description','date']]
        for obj in queryset:
            #table_data.append([doctor.first_name, doctor.last_name, doctor.specialization, doctor.phone])
            table_data.append([getattr(obj, field) for field in list_display])

        # Create the table
        table = Table(table_data)

        # Add style to the table
        style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black)])

        table.setStyle(style)

        # Add the table to the elements list
        elements.append(table)

        # Build the PDF document
        doc.build(elements)

        return response

    appointmentadmin.short_description = "Export appointment to PDF"

class receptionistReportView(View):
    def receptionistadmin(self, request):
        queryset = Receptionist.objects.all()
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="Receptionist.pdf"'

        # Create a PDF document
        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []

        # Define table data and style
        list_display = ['first_name', 'last_name','phone','address','gender','city']  # Example list_display
        table_data = [['First Name', 'Last Name','phone','address','gender','city']]
        for obj in queryset:
            #table_data.append([doctor.first_name, doctor.last_name, doctor.specialization, doctor.phone])
            table_data.append([getattr(obj, field) for field in list_display])

        # Create the table
        table = Table(table_data)

        # Add style to the table
        style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black)])

        table.setStyle(style)

        # Add the table to the elements list
        elements.append(table)

        # Build the PDF document
        doc.build(elements)

        return response

    receptionistadmin.short_description = "Export Doctors to PDF"

class feedbackReportView(View):
    def feedbackadmin(self, request):
        queryset = feedback_form.objects.all()
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="Feedback_form.pdf"'

        # Create a PDF document
        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []

        # Define table data and style
        list_display = ['first_name', 'last_name']  # Example list_display
        table_data = [['First Name', 'Last Name']]
        for obj in queryset:
            #table_data.append([doctor.first_name, doctor.last_name, doctor.specialization, doctor.phone])
            table_data.append([getattr(obj, field) for field in list_display])

        # Create the table
        table = Table(table_data)

        # Add style to the table
        style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black)])

        table.setStyle(style)

        # Add the table to the elements list
        elements.append(table)

        # Build the PDF document
        doc.build(elements)

        return response

    feedbackadmin.short_description = "Export Feedback_form to PDF"

class PDFReportView(View):
    def get(self, request):
        queryset = Receptionist.objects.all()  # Replace YourModel with your actual model name

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="doctors.pdf"'

        # Create a PDF document
        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []

        # Define table data and style
        list_display = ['first_name', 'last_name','city','phone','address']  # Example list_display
        table_data = [['First Name', 'Last Name','city','phone','address']]  # Corrected column names
        for obj in queryset:
            table_data.append([getattr(obj, field) for field in list_display])

        # Create the table
        table = Table(table_data)

        # Add style to the table
        style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black)])

        table.setStyle(style)

        # Add the table to the elements list
        elements.append(table)

        # Build the PDF document
        doc.build(elements)

        return response
class patientPDFReportView(View):
    def get(self, request):
        queryset = Patient.objects.all()  # Replace YourModel with your actual model name

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="patient.pdf"'

        # Create a PDF document
        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []

        # Define table data and style
        list_display = ['first_name', 'last_name','description','phone','address','description']  # Example list_display
        table_data = [['First Name', 'Last Name','description','phone','address','description']]  # Corrected column names
        for obj in queryset:
            table_data.append([getattr(obj, field) for field in list_display])

        # Create the table
        table = Table(table_data)

        # Add style to the table
        style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black)])

        table.setStyle(style)

        # Add the table to the elements list
        elements.append(table)

        # Build the PDF document
        doc.build(elements)

        return response

class appointmentPDFReportView(View):
    def get(self, request):
        queryset = Appointment.objects.all()  # Replace YourModel with your actual model name

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="Appointment.pdf"'

        # Create a PDF document
        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []

        # Define table data and style
        list_display = ['name', 'phone','email','doctor','date','time','note']  # Example list_display
        table_data = [['name', 'phone','email','doctor','date','time','note']]  # Corrected column names
        for obj in queryset:
            table_data.append([getattr(obj, field) for field in list_display])

        # Create the table
        table = Table(table_data)

        # Add style to the table
        style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black)])

        table.setStyle(style)

        # Add the table to the elements list
        elements.append(table)

        # Build the PDF document
        doc.build(elements)

        return response

class receptionistPDFReportView(View):
    def get(self, request):
        queryset = Receptionist.objects.all()  # Replace YourModel with your actual model name

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="Receptionist.pdf"'

        # Create a PDF document
        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []

        # Define table data and style
        list_display = ['first_name', 'last_name','phone','address','gender','city']  # Example list_display
        table_data = [['First Name', 'Last Name','phone','address','gender','city']]  # Corrected column names
        for obj in queryset:
            table_data.append([getattr(obj, field) for field in list_display])

        # Create the table
        table = Table(table_data)

        # Add style to the table
        style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black)])

        table.setStyle(style)

        # Add the table to the elements list
        elements.append(table)

        # Build the PDF document
        doc.build(elements)

        return response

class feedbackPDFReportView(View):
    def get(self, request):
        queryset = FeedBackForm.objects.all()  # Replace YourModel with your actual model name

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="FeedbackForm.pdf"'

        # Create a PDF document
        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []

        # Define table data and style
        list_display = ['first_name', 'last_name']  # Example list_display
        table_data = [['First Name', 'Last Name']]  # Corrected column names
        for obj in queryset:
            table_data.append([getattr(obj, field) for field in list_display])

        # Create the table
        table = Table(table_data)

        # Add style to the table
        style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black)])

        table.setStyle(style)

        # Add the table to the elements list
        elements.append(table)

        # Build the PDF document
        doc.build(elements)

        return response
####################################END##############################

def doctor_wise_appointment_list(request):
    template_name = 'appointment/doc_appointmentlist.html'

    obj_list = Appointment.objects.raw("select * from hospital_appointment where doctor_id in (select id from hospital_doctor where user_id in(%s))", [request.user.id])

    context = {
        'object_list' : obj_list
    }
    return render(request, template_name, context)


def doctor_wise_patient_list(request):
    template_name = 'hospital/patientlist.html'

    obj_list = Appointment.objects.raw("select * from hospital_patient where id in (select patient_id from hospital_appointment where doctor_id in(select id from hospital_doctor where user_id in (%s)))", [request.user.id])
    context = {
        'object_list' : obj_list
    }
    return render(request, template_name, context)


def delete_appointment(request,id):
    Appointment.objects.filter(id=id).delete()
    return redirect('patient_appointment_list')


def delete_appointment_for_doc(request,id):
    Appointment.objects.filter(id=id).delete()
    return redirect('doctor_wise_appointment_list')