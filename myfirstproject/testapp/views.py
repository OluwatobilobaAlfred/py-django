from django.shortcuts import render
from django.http import HttpResponse

from .models import Tour

# Create your views here.
def index(request):
    tours =  Tour.objects.all()  # Fetch all tours from the database
    return render(request, "tours/index.html", {"tours": tours})