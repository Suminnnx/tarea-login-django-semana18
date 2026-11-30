from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login,logout
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

def inicio(request):
    return render(request,"inicio.html")

@login_required
def perfil(request):
    return render(request,"perfil.html")

@login_required
def panel(request):
    return render(request,"panel.html")

def registro_view(request):
    if request.user.is_authenticated:
        return redirect("inicio")
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect("inicio")
    else:
        form = UserCreationForm()
    return render(request,"registro.html",{"form":form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect("inicio")
    if request.method == "POST":
        form = AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            login(request,form.get_user())
            return redirect("inicio")
    else:
        form = AuthenticationForm(request)
    return render(request,"login.html",{"form":form})

@require_POST
def logout_view(request):
    logout(request)
    return redirect("login")