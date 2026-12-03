from django.urls import  path
from .views import crear_galleta, lista_galletas, editar_galleta, eliminar_galleta

urlpatterns = [
    path('crear/', crear_galleta, name='crear-galleta'),
    path('lista/', lista_galletas , name='lista-galletas'),
    path('editar/<int:pk>', editar_galleta , name='editar-galleta'),
    path('eliminar/<int:pk>', eliminar_galleta , name='eliminar-galleta'),    
]
