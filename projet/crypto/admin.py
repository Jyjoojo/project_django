from django.contrib import admin
from crypto.models import *

# Register your models here.
class CompteAdmin(admin.ModelAdmin):
    list_display = ("proprietaire", "created_on", "slug",)
    empty_value_display = "Inconnu"
    

admin.site.register(Compte, CompteAdmin)


class PlateformeAdmin(admin.ModelAdmin):
    pass

admin.site.register(Plateforme, PlateformeAdmin)