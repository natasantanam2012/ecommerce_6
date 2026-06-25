from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from .models import Paciente, Orden

@csrf_exempt
def registro(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        if u and p:
            if not User.objects.filter(username=u).exists():
                User.objects.create_user(username=u, password=p)
                return redirect('login')
            else:
                return render(request, 'core/registro.html', {'error': 'El usuario ya existe'})
    return render(request, 'core/registro.html')

@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        user = authenticate(request, username=request.POST.get('username'), password=request.POST.get('password'))
        if user:
            login(request, user)
            return redirect('dashboard')
        return render(request, 'core/login.html', {'error': 'Credenciales incorrectas'})
    return render(request, 'core/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='/')
def dashboard(request):
    if request.method == 'POST':
        if 'nombre_paciente' in request.POST:
            Paciente.objects.create(doctor=request.user, nombre=request.POST.get('nombre_paciente'))
        elif 'paciente_id' in request.POST:
            p = Paciente.objects.get(id=request.POST.get('paciente_id'))
            Orden.objects.create(paciente=p, detalle=request.POST.get('detalle'))
    
    pacientes = Paciente.objects.filter(doctor=request.user)
    return render(request, 'core/dashboard.html', {'pacientes': pacientes, 'username': request.user.username})
