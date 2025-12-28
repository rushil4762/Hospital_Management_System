from .forms import DoctorSignUpForm, ReceptionistSignUpForm, DoctorForm, ReceptionistForm, PatientSignUpForm, \
    PatientForm, AppointmentForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import User,Doctor,Receptionist,Patient,Appointment
from django.views.generic import View,ListView, DetailView, TemplateView
from .forms import FeedBackForm
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages



################################COmmon start ####################

class HomeView(TemplateView):
    template_name = "hospital/index.html"
   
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
    def get(self, request, *args, **kwargs):
        context = {
            'doctors': Doctor.objects.all()
        }
        return render(request, "appointment/index.html", context)


def save_appointment(request):
    if request.method == 'POST':

        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("patient_appointment_list")
        else:
            return render(request,'appointment/index.html', {'error_message': 'Please Enter valid values again.'})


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