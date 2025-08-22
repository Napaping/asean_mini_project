from django.contrib import admin
from .models import Asean

class AseanAdmin(admin.ModelAdmin):
    list_display=('Country','Capital')
admin.site.register(Asean,AseanAdmin)
# Register your models here.
