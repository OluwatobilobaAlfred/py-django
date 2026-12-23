from django.contrib import admin
from .models import Tour #import the Tour model from the models.py file
# Register your models here.
admin.site.register(Tour)  # Register the Tour model with the admin site