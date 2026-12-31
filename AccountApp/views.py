from django.shortcuts import render,get_object_or_404
from django.http import  HttpResponse
from .models import Speciality,Patient,Doctor
from django.views.generic import ListView, CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy,reverse
from django.http import Http404
from AppointmentApp.models import Appointment
from AppointmentApp.forms import AppointmentForm
from .forms import inscriptionPatientForm,inscriptionDoctorform
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required

@login_required #protection
def home(req,name):
    return HttpResponse(f" karim was here {name} ")

"""def  listspecialites(request):
    liste=Speciality.objects.all()
    return render(request,"accounts/liste.html",{
        'specialities':liste
    })"""
    
class listspecialitesView(ListView):
    model=Speciality
    template_name="accounts/liste.html"
    context_object_name='specialities'

class add_spec(LoginRequiredMixin ,CreateView):
    model=Speciality
    template_name ="accounts/form.html"
    fields="__all__"
    success_url=reverse_lazy('listspecialites')
     
    
    
def detailSpeciality(req,id):
    try:
        
        speciality=Speciality.objects.get(pk=id)
        liste_doc =speciality.doctors.all()
    except Speciality.DoesNotExist:
        raise Http404("this doctor dose not exist")
    
    return render(req,"accounts/detaile_specia.html",{
        "i":speciality,
        "doctors":liste_doc
        
    })

class listpationview( LoginRequiredMixin,ListView):
    model=Patient
    template_name="accounts/listpatient.html"
    context_object_name='patients'
    
class lesrendv( LoginRequiredMixin,ListView):
    model=Appointment
    template_name="accounts/RendezVousPa.html"
    context_object_name='listerendezvous'
    def get_queryset(self):
        self.patient=get_object_or_404(Patient,pk=self.kwargs[ 'user_id'])
        return (Appointment.objects.filter(patient=self.patient).select_related("doctor"))
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context["patient"]=self.patient
        return context 

class updateRendView(LoginRequiredMixin,UpdateView):
    model=Appointment
    # par default fields=['appointment_date','reason']
    form_class=AppointmentForm
    template_name='accounts/updaterdv.html'
   # success_url=reverse_lazy('')
    def get_success_url(self):
        return reverse('listrendvPatient',args=[self.object.patient_id])

class deleteAppointment(LoginRequiredMixin,DeleteView):
    model=Appointment
    template_name="accounts/confirmation.html"
    def get_success_url(self):
            return reverse('listrendvPatient',args=[self.object.patient_id])
 
 #seance 31/12/2026   
class  PatientCreationForm(CreateView):
    model=Patient
    template_name='accounts/formsPatient.html'
    form_class=inscriptionPatientForm
    success_url=reverse_lazy('login')

class  CreationformDoctor(CreateView):
    model=Doctor
    template_name='accounts/formDoctor.html'
    form_class=inscriptionDoctorform
    success_url=reverse_lazy('login')
    
    