from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from reposteria import models
from .forms import GalletaForm
# Create your views here.

def lista_galletas(request):
    galletas= models.Galleta.objects.all()

    context= {
        'galletas': galletas
    }
    return render(request, 'lista_galletas.html', context)

@login_required
def crear_galleta(request):

    if request.method == 'POST':
        form= GalletaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista-galletas')
    else:
        form= GalletaForm()

    context= {
        'form': form
    }
    return render(request, 'crear.html', context)

@login_required
def editar_galleta(request, pk):
    galleta_editar = get_object_or_404(models.Galleta , pk=pk)

    if request.method == 'POST':
        form= GalletaForm(request.POST, instance=galleta_editar)
        if form.is_valid():
            form.save()
            return redirect('lista-galletas')
    else:
        form= GalletaForm(instance=galleta_editar)

    context= {
        'form': form,
        'galleta': galleta_editar,
    }
    return render(request, 'editar.html', context)

@login_required
def eliminar_galleta(request, pk):
    galleta = get_object_or_404(models.Galleta , pk=pk)

    galleta.estado=False
    galleta.save()

    return redirect('lista-galletas')