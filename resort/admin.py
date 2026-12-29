from django.contrib import admin

from .models import Enquiry


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ["name", "phone", "check_in", "check_out", "adults", "children", "infants", "created", "answered"]
    list_editable = ["answered"]
    list_filter = ["answered", "check_in"]
    search_fields = ["name", "phone"]
    readonly_fields = ["created"]
