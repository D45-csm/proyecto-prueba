from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import LoginForm

# Create your views here.
def login_view(request):
    if request.method == 'POST':
        form= LoginForm(request, data= request.POST)
        if form.is_valid():
            usuario= form.get_user()
            login(request, usuario)
            return redirect('inicio')
    else:
        form= LoginForm()

    context= {'form' : form}
    return render(request, 'login.html', context )

def logout_view(request):
    logout(request)
    return redirect('inicio')