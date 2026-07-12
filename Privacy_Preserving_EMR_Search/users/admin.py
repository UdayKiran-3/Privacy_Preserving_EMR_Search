from django.contrib import admin
from .models import User, Patient, EMR


# 👤 USER ADMIN
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'role', 'is_active')
    list_filter = ('role', 'is_active')
    search_fields = ('name', 'email')


# 🧑 PATIENT ADMIN
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'problem', 'assigned_doctor')
    search_fields = ('name', 'problem')


# 🧾 EMR ADMIN
class EMRAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'short_data')
    search_fields = ('patient__name',)

    def short_data(self, obj):
        return obj.encrypted_data[:50]  # show first 50 chars
    short_data.short_description = "Encrypted Data"


# 🔗 REGISTER MODELS
admin.site.register(User, UserAdmin)
admin.site.register(Patient, PatientAdmin)
admin.site.register(EMR, EMRAdmin)