from django.contrib import admin
from .models import Category, MenuItem  # importe tes modèles

# Enregistrement simple
admin.site.register(Category)
admin.site.register(MenuItem)
