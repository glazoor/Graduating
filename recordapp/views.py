from django.shortcuts import render
from . import views
from .models import Student

def home(request):
    return render(request, 'recordapp/home.html')

def record_list(request):
    records = [
        {"id": 1, "name": "Reyes, Mark Angelo", "course": "BSCS", "grade": 95},
        {"id": 2, "name": "Santos, Maria Claire", "course": "BSIT", "grade": 88},
        {"id": 3, "name": "Dela Cruz, John Paul", "course": "BSCS", "grade": 74},
        {"id": 4, "name": "Garcia, Anne Nicole", "course": "BSIT", "grade": 91},
        {"id": 5, "name": "Lopez, Carlo Miguel", "course": "BSCS", "grade": 69}
    ]

    return render(request, 'recordapp/list.html', {
        'records': records
    })