from django.contrib.auth.forms import UserCreationForm
from .models import Patient,Doctor
from django import forms
class inscriptionPatientForm(UserCreationForm):
    class Meta :
        model=Patient
        fields=( 'username',
            'first_name',
            'email',
            'national_id',
            'phone',
            'birth_date')
        labels={
            'national_id': 'Identifiant national'
        }
        widgets = {
            'birth_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }

class inscriptionDoctorform(UserCreationForm):
    class Meta:
        model = Doctor
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'license_number',
            'phone',
            'specialties',
        )

        labels = {
            'license_number': 'License number',
        }
        