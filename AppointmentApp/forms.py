from django import forms 
from .models import Appointment
class AppointmentForm(forms.ModelForm):
    class Meta:
        model=Appointment
        fields=["appointment_date","reason"]
        labels={
            "appointment_date":"date de rdv",
            "reason":"la reason"
        }
        widgets={
            'appointment_date':forms.DateTimeInput(
                attrs={'type':'datetime-loacal'},
                format="%Y-%mT%H:%M"
                
            ),
            'reason':forms.Textarea(attrs={'rows':3})
            
        }    