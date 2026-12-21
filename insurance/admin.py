from django.contrib import admin
from .models import Claim, Insurance, InsuredPerson


@admin.register(InsuredPerson)
class InsuredPersonAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "phone", "city")
    search_fields = ("first_name", "last_name", "email")


@admin.register(Insurance)
class InsuranceAdmin(admin.ModelAdmin):
    list_display = ("insured_person", "insurance_type", "subject", "amount", "valid_from", "valid_to")
    list_filter = ("insurance_type",)
    search_fields = ("insured_person__last_name", "subject")


@admin.register(Claim)
class ClaimAdmin(admin.ModelAdmin):
    list_display = ("id", "insurance", "incident_date", "claimed_amount", "status")
    list_filter = ("status",)
