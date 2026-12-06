from django.shortcuts import render

# Create your views here.
def login_barber(request):  
    return render(request, 'receptor/login_barber.html')