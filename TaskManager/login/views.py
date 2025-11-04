# Em core/views.py
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def pagina_login(request):
    return render(request, 'login/login.html')

def pagina_registro(request):
    return render(request, 'login/register.html')

@login_required 
def pagina_dashboard(request):
    contexto = {'utilizador': request.user}
    return render(request, 'login/dashboard.html', contexto)