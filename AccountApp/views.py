from django.shortcuts import render
from django.http import  HttpResponse
from .models import Speciality
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy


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

class add_spec(CreateView):
    model=Speciality
    template_name ="accounts/form.html"
    fields="__all__"
    success_url=reverse_lazy('listspecialites')
     
    
    
def detailSpeciality(req,id):
    try:
        
        speciality=Speciality.objects.get(pk=id)
        liste_doc=Speciality.doctors.all()
    except Speciality.DoesNotExist:
        raise Http404("this doctor dose not exist")
    
    return render(req,"accounts/detaile_specia.html",{
        "i":speciality,
        "doctor":liste_doc
        
    })
    
    