from django.contrib import admin
from .models import Activite, Responsable, Materiel

admin.site.register(Activite)
admin.site.register(Responsable)
admin.site.register(Materiel)