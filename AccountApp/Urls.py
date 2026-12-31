from django.urls import path
from .views import * 
from django.contrib.auth.views import LoginView,LogoutView

urlpatterns=[
    path('home/<str:name>',home,name="Homepage"),
   #path('specialities/',listspecialites,name="listspecialites"), avec fonction 
    path('specialities/',listspecialitesView.as_view(),name="listspecialites"),
    path('specialities/<int:id>/',detailSpeciality,name="detailSpeciality"),
    path('specialities/create',add_spec.as_view(),name="createSpecialites"),
    path('patients/',listpationview.as_view(),name="listePatients"),
    path('patients/<int:user_id>/rdv/',lesrendv.as_view(),name="listrendvPatient"),
    path('patients/<int:pk>/rdv/update/',updateRendView.as_view(),name="updateRdv"),
    path('patients/<int:pk>/rdv/delete/',deleteAppointment.as_view(),name="deleteRdv"),
    path('login/',LoginView.as_view(template_name="accounts/login_forms.html"),name="login"),
    path('logout/',LogoutView.as_view(),name="logout"),
    path('patients/register',PatientCreationForm.as_view(),name="patient_register"),
    path('doctors/register',CreationformDoctor.as_view(),name="doctors_register"),
    
    
]