
from django.contrib import admin

# Register your models here.
from AppointmentApp.models import Appointment
from django.utils import timezone
from datetime import timedelta 
#admin.site.register(Appointment)

#3/12/2026
class DateAppointmentFiltre(admin.SimpleListFilter):
    title="date de rdv" #titre de l'interface 
    parameter_name='filtre'
    def lookups(self, request, model_admin):
        return[("today","TODAY"),("upcaming","upcoming"),("week","THIS week")]
    
    def queryset(self, request, queryset):
        today=timezone.now()
        if self.value()=='today':
            return queryset.filter(appointment_date=today)
        if self.value()=='upcaming':
            return queryset.filter(appointment_date=today)
        if self.value()=='week':
            start=today  - timedelta(days=today.weekday)
            end=start +timedelta(days=6)
            return  queryset.filter(appointment_date__range(start,end))
        
        return 

@admin.action(description="make them confirmed")
def confirmed_appointment(model,req,queryset):
    queryset.update(status="CONFIRMED")
    
#enrig personalise
@admin.register(Appointment)
class AppointmentAdminpPers(admin.ModelAdmin):
    list_display = ("reason","status","duration_minute","appointment_date")
    list_filter = ("reason", "appointment_date",DateAppointmentFiltre)
    list_editable=("status",)
    search_fileds=("status","status")
    ordering=("-appointment_date",)
    list_per_page=2
    fieldsets = (
        ('Description', {
            'fields': ('reason', 'status', 'discription')
        }),

        ('Date + Duration', {
            'fields': ('appointment_date', 'duration_minute')
        }),

        ('Patients / Doctors', {
            'fields': ('doctor', 'patient')
        }),

        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')



   

#@admin.register(Appointment)
#class AppointmentAdminpPers(admin.ModuelAdmin):
  #  list_display=("reason","status","duration_minute","appointment_date")  
   #  admin.site.register(Appointment,AppointmentAdminPers)"""