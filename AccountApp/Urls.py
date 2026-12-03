from django.urls import path
from .views import * 

urlpatterns=[
    path('home/<str:name>',home,name="Homepage"),
   #path('specialities/',listspecialites,name="listspecialites"), avec fonction 
    path('specialities/',listspecialitesView.as_view(),name="listspecialites"),
    path('specialities/<int:id>/',detailSpeciality,name="detailSpeciality"),
    path('specialities/create',add_spec.as_view(),name="createSpecialites")
    
    
]