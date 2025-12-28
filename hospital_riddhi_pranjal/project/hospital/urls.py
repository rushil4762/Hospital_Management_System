from django.urls import path
from . import views
from .views import (feedback_form)
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth  import views as auth_views
#from .views import docteradmin
from hospital.views import docteradmin,patientadmin,receptionistadmin,feedbackadmin,appointmentadmin  # Ensure you're importing from the correct location
from .views import PDFReportView,patientPDFReportView,appointmentPDFReportView,receptionistPDFReportView,feedbackPDFReportView
from .views import ReportView,patientReportView,appointmentReportView,receptionistReportView,feedbackReportView



6
urlpatterns = [

    path('', views.HomeView.as_view(), name='index'),
    path('doctors/', views.DoctorListView.as_view(), name="doctors"),
    path('about/', views.About.as_view(), name="about"),
    path('contact/', views.ContactView.as_view(), name="contact"),
    path('feedback_form/', feedback_form, name='feedback'),

    path('dregister/', views.doctorRegister, name='dregister'),
    path('dlogin/', views.doctorLogin, name='dlogin'),
    path('dprofile/', views.doctorProfile, name='dprofile'),
    path('dcreate/', views.createDoctor, name='dcreate'),
    path('dupdate/<int:id>/', views.updateDoctor, name='dupdate'),

    path('receptionist-list/', views.ReceptionistListView.as_view(), name='receptionist-list'),
    path('patient-list/', views.PatientListView.as_view(), name='patient-list'),
    path('report/', views.Report.as_view(), name='report'),

    path('payment-list/', views.PaymentList.as_view(), name='payment-list'),
    path('patient-payment/', views.PatientPaymentList.as_view(), name='patient-payment'),

    path('rlogin/', views.receptionistLogin, name='rlogin'),
    path('rregister/', views.receptionistRegister, name='rregister'),
    path('rprofile/', views.receptionistProfile, name='rprofile'),
    path('rcreate/', views.createReceptionist, name='rcreate'),
    path('rupdate/<int:id>/', views.updateReceptionist, name='rupdate'),

    path('plogin/', views.patientLogin, name='plogin'),
    path('pregister/', views.patientRegister, name='pregister'),
    path('pprofile/', views.patientProfile, name='pprofile'),
    path('pcreate/', views.createPatient, name='pcreate'),
    path('pupdate/<int:id>/', views.updatePatient, name='pupdate'),

    path('logout/',views.Logout,name='logout'),

    path('appointment/', views.AppointmentView.as_view(), name="appointment"),
    path('dappointment-list/', views.AppointmentListView.as_view(), name="dappointment-list"),
    path('save_appointment/', views.save_appointment, name='save_appointment'),
    path('patient_appointment_list/', views.patient_appointment_list, name='patient_appointment_list'),
    path('doctor_wise_appointment_list/', views.doctor_wise_appointment_list, name='doctor_wise_appointment_list'),
    path('doctor_wise_patient_list/', views.doctor_wise_patient_list, name='doctor_wise_patient_list'),
    path('delete_appointment/<int:id>/', views.delete_appointment, name='delete_appointment'),
    path('delete_appointment_for_doc/<int:id>/', views.delete_appointment_for_doc, name='delete_appointment_for_doc'),
    
    #path('appointment-report/', PDFReportView.as_view(), name='appointment_report'),
    #path('export-csv/', PDFReportView.as_view(), name='export_csv'),
    #path('export-csv/', PDFReportView.as_view(), name='export_csv'),  # Define URL pattern
    #path('export-pdf/', PDFReportView.as_view(), name='export_pdf'),
    path('export-csv/', docteradmin, name='export_csv'),
    path('generate-pdf/', PDFReportView.as_view(), name='generate_pdf'),
    path('generate-report/', ReportView.as_view(), name='generate_report'),

    path('export-csv/', patientadmin, name='export_csv'),
     path('pgenerate-pdf/', patientPDFReportView.as_view(), name='pgenerate_pdf'),
      path('pgenerate-report/', patientReportView.as_view(), name='pgenerate_report'),

    path('export-csv/', appointmentadmin, name='export_csv'),
    path('appgenerate-pdf/', appointmentPDFReportView.as_view(), name='appgenerate_pdf'),
    path('appgenerate-report/', appointmentReportView.as_view(), name='appgenerate_report'),

    path('export-csv/', receptionistadmin, name='export_csv'),
    path('rgenerate-pdf/', receptionistPDFReportView.as_view(), name='rgenerate_pdf'),
    path('rgenerate-report/', receptionistReportView.as_view(), name='rgenerate_report'),

    path('export-csv/', feedbackadmin, name='export_csv'),
    path('fgenerate-pdf/', feedbackPDFReportView.as_view(), name='fgenerate_pdf'),
    path('fgenerate-report/', feedbackReportView.as_view(), name='fgenerate_report'),

]