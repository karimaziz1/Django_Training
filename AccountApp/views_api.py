from rest_framework import viewsets
from .models import Speciality
from .seriallizers import SpecialiteSerialisation

class SpecialityViewSet(viewsets.ModelViewSet):
    queryset=Speciality.objects.all()
    serializer_class=SpecialiteSerialisation
    