from .models import Galleta
from django.forms import ModelForm

class GalletaForm(ModelForm):
    class Meta:
        model= Galleta
        fields= ['nombre', 'tipo', 'descripcion', 'estado']
        labels= {
            'fecha_creacion' : 'fecha de creacion'
        }