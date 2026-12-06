from django.contrib import admin
from .models import Clinica


@admin.register(Clinica)
class ClinicaAdmin(admin.ModelAdmin):
    list_display = ("nome", "cnpj", "telefone", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("nome", "cnpj")