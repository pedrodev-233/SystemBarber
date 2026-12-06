from django.shortcuts import redirect, render

# Create your views here.   
def login_view(request):
    return render(request, 'receptor/login.html')