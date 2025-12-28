from .models import Doctor


def footer_content(request):

    doctors = Doctor.objects.all()
    context = {

        'doctors': doctors
    }
    return context
