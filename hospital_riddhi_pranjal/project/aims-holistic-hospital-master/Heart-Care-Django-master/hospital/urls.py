from django.urls import path
from . import views
from .views import (feedback_form)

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
]
