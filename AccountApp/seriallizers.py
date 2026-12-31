from  rest_framework import serializers
from .models import Speciality
class SpecialiteSerialisation(serializers.ModelSerializer):
    class Meta :
        model=Speciality
        fields ='__all__'
        read_only_fields=('created_at','updated_at')
        
    
