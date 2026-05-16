from django.contrib import admin
from .models import Invoice
# Register your models here.

class InvoiceAdmin(admin.ModelAdmin):
    list_display=(
        'id',
        'appointment',
        'generated_by',
        'amount',
        'status',
        'created_at'
    )
    
    list_filter=['status','created_at']
    search_fields=['generated_by__username','appointment__id']

admin.site.register(Invoice,InvoiceAdmin)